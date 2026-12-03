#!/usr/bin/env python3
"""中文图表多维质量评分与回归验证工具（结构/几何 + 现代中文审美 + 窄屏阅读）。

用法：
    python3 tools/eval_diagram.py path/to/diagram.html [--mobile] [--require-embedded]
    python3 tools/eval_diagram.py path/to/dir/ [--mobile] [--json]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/diagram-design-cn"
sys.path.insert(0, str(SKILL / "scripts"))
import check as skill_check  # noqa: E402
from embed_fonts import EMBED_RE  # noqa: E402

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TEXT_TAG_RE = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.S)
TRACKING_RE = re.compile(r'letter-spacing\s*=\s*["\']([\d.]+)em["\']')
CSS_SERIF_H1_RE = re.compile(r"h1\s*\{[^}]*font-family\s*:\s*var\(--font-serif\)", re.S)
MICRO_BADGE_RE = re.compile(
    r'<rect\b[^>]*\bheight="(?:1[0-4]|[7-9])"[^>]*\brx="2"[^>]*\bstroke=',
    re.S,
)


def craft_checks(html: str) -> tuple[list[str], list[str]]:
    """检查现代中文视觉契约的核心启发式项（返回 errors, notes）。"""
    errors: list[str] = []
    notes: list[str] = []

    # 1. 检测中文大字距（排除「图例」固定标签）
    stretched = []
    for attrs, body in TEXT_TAG_RE.findall(html):
        plain = re.sub(r"<[^>]+>", "", body).strip()
        if not plain or plain == "图例" or not CJK_RE.search(plain):
            continue
        m = TRACKING_RE.search(attrs)
        if m and float(m.group(1)) >= 0.10:
            stretched.append(f"{plain} ({m.group(1)}em)")
    if stretched:
        errors.append(f"中文大字距（违背自然字距规范）：{', '.join(stretched[:4])}")

    # 2. 检测旧版衬线 H1（非皮肤文件）
    if CSS_SERIF_H1_RE.search(html):
        notes.append("页面 H1 仍使用 --font-serif，新图默认应使用无衬线 600")

    # 3. 检测过度堆砌角落微型方框标签（Visio 风格）
    micro_badges = len(MICRO_BADGE_RE.findall(html))
    if micro_badges >= 4:
        notes.append(f"检测到 {micro_badges} 个微型方框角标（rx=2, h≤14），建议去 Visio 化、改以中文排版为主角")

    # 4. 检测响应式滚动容器
    if "diagram-container" not in html:
        notes.append("缺少 .diagram-container 局部横向滚动容器，窄屏可能整页溢出")

    return errors, notes


def run_mobile_check(path: Path) -> dict:
    proc = subprocess.run(
        [sys.executable, str(SKILL / "scripts/reading_check.py"), str(path), "--width", "360", "--height", "800"],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    if proc.returncode != 0:
        return {"ok": False, "error": (proc.stderr or proc.stdout).strip()}
    data = json.loads(proc.stdout)
    after = data.get("after", {})
    ok = (
        after.get("documentWidth", 9999) <= 360
        and after.get("minCjkScreenPx", 0) >= 10
        and not after.get("clippedElements")
    )
    return {"ok": ok, "metrics": after}


def evaluate_file(path: Path, mobile: bool = False, require_embedded: bool = False) -> dict:
    html = path.read_text(encoding="utf-8")
    struct_errors, struct_warnings = skill_check.verify(path, mode="diagram")
    craft_errors, craft_notes = craft_checks(html)
    embedded = bool(EMBED_RE.search(html))
    if require_embedded and CJK_RE.search(html) and not embedded:
        struct_errors.append("交付件含汉字但未内嵌字体子集")

    mobile_result = run_mobile_check(path) if mobile else None
    mobile_ok = True if mobile_result is None else mobile_result["ok"]
    passed = not struct_errors and not craft_errors and mobile_ok
    return {
        "file": str(path),
        "passed": passed,
        "embedded_fonts": embedded,
        "struct_errors": struct_errors,
        "struct_warnings": struct_warnings,
        "craft_errors": craft_errors,
        "craft_notes": craft_notes,
        "mobile": mobile_result,
    }


def collect_targets(paths: list[Path]) -> list[Path]:
    found: list[Path] = []
    for p in paths:
        if p.is_dir():
            found.extend(sorted(p.glob("*.html")))
        elif p.is_file():
            found.append(p)
        else:
            raise FileNotFoundError(f"路径不存在：{p}")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="+", type=Path, help="要评估的 HTML 文件或目录")
    parser.add_argument("--mobile", action="store_true", help="同时运行 360px 窄屏 reading_check")
    parser.add_argument("--require-embedded", action="store_true", help="要求已运行 embed_fonts.py")
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args()

    files = collect_targets(args.targets)
    results = [evaluate_file(f, mobile=args.mobile, require_embedded=args.require_embedded) for f in files]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            status = "PASS" if r["passed"] else "FAIL"
            name = Path(r["file"]).name
            font_tag = "已内嵌" if r["embedded_fonts"] else "未内嵌"
            mobile_tag = ""
            if r["mobile"]:
                m = r["mobile"]
                if m["ok"]:
                    px = m["metrics"].get("minCjkScreenPx")
                    mobile_tag = f" · 360px 最小汉字 {px}px"
                else:
                    mobile_tag = " · 360px 阅读未通过"
            print(f"{status} {name}（{font_tag}{mobile_tag}）")
            for err in r["struct_errors"] + r["craft_errors"]:
                print(f"  - {err}")
            for note in r["craft_notes"]:
                print(f"  ~ {note}")
        ok_count = sum(1 for r in results if r["passed"])
        print(f"评估完成：{ok_count}/{len(results)} 通过")
    return 0 if all(r["passed"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
