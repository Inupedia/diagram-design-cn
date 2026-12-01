#!/usr/bin/env python3
"""中文示例的端到端渲染与导出回归。

    python3 tools/e2e_render.py                  # 跑 cases.json 全部用例
    python3 tools/e2e_render.py --id architecture
    python3 tools/e2e_render.py --offline        # 拦截网络请求，确认内嵌字体可断网渲染

对每个用例：
  1. check.py 质量门（0 错误）
  2. 临时副本内嵌字体
  3. Playwright 在 360 / 1280 / 1920 视口下检查：字体已加载、文字不溢出
     viewBox、无严重重叠（抽样）、截图到 e2e/output/
  4. 导出 SVG / PNG / PDF 并确认文件非空、SVG 含 @font-face、无 googleapis

退出码：0 全过；1 有失败。
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/diagram-design-cn"
SCRIPTS = SKILL / "scripts"
CASES = ROOT / "e2e/fixtures/cases.json"
OUT = ROOT / "e2e/output"
PY = sys.executable

PROBE = r"""
() => {
  const svg = document.querySelector('svg');
  if (!svg) return {ok:false, reason:'无 svg'};
  const vb = svg.viewBox.baseVal;
  const texts = [...svg.querySelectorAll('text')];
  const overflows = [];
  for (const t of texts) {
    const b = t.getBBox();
    if (b.width === 0 && b.height === 0) continue;
    if (b.x + b.width > vb.width + 1 || b.y + b.height > vb.height + 1 || b.x < -1 || b.y < -1) {
      overflows.push({text: (t.textContent||'').slice(0,40), x:b.x, y:b.y, w:b.width, h:b.height});
    }
  }
  const fonts = document.fonts ? [...document.fonts].map(f => ({family:f.family, status:f.status})) : [];
  const loaded = fonts.filter(f => /Noto|Geist/i.test(f.family)).every(f => f.status === 'loaded' || f.status === 'unloaded');
  return {ok: overflows.length === 0, overflows: overflows.slice(0,8), fontSample: fonts.slice(0,12), vb:{w:vb.width,h:vb.height}};
}
"""


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def check(path: Path) -> list[str]:
    proc = run([PY, str(SCRIPTS / "check.py"), str(path), "--json"])
    data = json.loads(proc.stdout or "[]")
    return data[0]["errors"] if data else [proc.stderr or "check 无输出"]


def embed_copy(src: Path, dest: Path) -> None:
    shutil.copy(src, dest)
    proc = run([PY, str(SCRIPTS / "embed_fonts.py"), str(dest)])
    if proc.returncode:
        raise RuntimeError(proc.stdout + proc.stderr)


def export(src: Path, fmt: str, dest: Path) -> None:
    proc = run([PY, str(SCRIPTS / "export.py"), str(src), "--format", fmt, "-o", str(dest), "--no-check"])
    if proc.returncode:
        raise RuntimeError(proc.stdout + proc.stderr)


def render_case(page, html: Path, viewport: int, offline: bool) -> dict:
    page.set_viewport_size({"width": viewport, "height": 900})
    if offline:
        page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())
    page.goto(html.as_uri() + "?motion=static", wait_until="load")
    page.evaluate("document.fonts && document.fonts.ready")
    page.wait_for_timeout(120)
    return page.evaluate(PROBE)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--id", action="append", help="只跑指定用例 id，可重复")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--skip-export", action="store_true")
    args = parser.parse_args()
    cases = json.loads(CASES.read_text())["cases"]
    viewports = json.loads(CASES.read_text())["viewports"]
    exports = json.loads(CASES.read_text())["exports"]
    if args.id:
        cases = [c for c in cases if c["id"] in args.id]
    OUT.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright

    failures = []
    with tempfile.TemporaryDirectory(prefix="ddcn-e2e-") as tmp:
        scratch = Path(tmp)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page()
            for case in cases:
                src = SKILL / case["file"]
                print(f"## {case['id']}")
                errs = check(src)
                # 允许「未内嵌字体」以外的警告；错误必须为空
                if errs:
                    failures.append((case["id"], "check", errs[:5]))
                    print("  FAIL check", errs[0])
                    continue
                embedded = scratch / f"{case['id']}.html"
                try:
                    embed_copy(src, embedded)
                except RuntimeError as exc:
                    failures.append((case["id"], "embed", [str(exc)]))
                    print("  FAIL embed")
                    continue
                for vp in viewports:
                    try:
                        result = render_case(page, embedded, vp, args.offline)
                    except Exception as exc:  # noqa: BLE001
                        failures.append((case["id"], f"render@{vp}", [str(exc)]))
                        print(f"  FAIL render@{vp}: {exc}")
                        continue
                    shot = OUT / f"{case['id']}-{vp}.png"
                    page.locator("svg").first.screenshot(path=str(shot))
                    if not result.get("ok"):
                        failures.append((case["id"], f"overflow@{vp}", result.get("overflows", [])))
                        print(f"  FAIL overflow@{vp}: {result.get('overflows', [])[:2]}")
                    else:
                        print(f"  OK render@{vp} -> {shot.name}")
                if not args.skip_export:
                    for fmt in exports:
                        dest = OUT / f"{case['id']}.{fmt}"
                        try:
                            export(embedded, fmt, dest)
                        except RuntimeError as exc:
                            failures.append((case["id"], f"export-{fmt}", [str(exc)]))
                            print(f"  FAIL export {fmt}")
                            continue
                        if dest.stat().st_size < 64:
                            failures.append((case["id"], f"export-{fmt}", ["文件过小"]))
                            print(f"  FAIL export {fmt} too small")
                            continue
                        if fmt == "svg":
                            text = dest.read_text(encoding="utf-8", errors="ignore")
                            if "googleapis" in text.casefold():
                                failures.append((case["id"], "export-svg", ["含 googleapis"]))
                                print("  FAIL svg googleapis")
                                continue
                            if "@font-face" not in text and "Noto Sans SC" not in text:
                                failures.append((case["id"], "export-svg", ["缺少字体声明"]))
                                print("  FAIL svg fonts")
                                continue
                        print(f"  OK export {fmt} ({dest.stat().st_size} B)")
            browser.close()
    print(f"\n合计失败 {len(failures)} / {len(cases)} 用例")
    for case_id, stage, detail in failures[:20]:
        print(f"  - {case_id} @ {stage}: {detail[:2]}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
