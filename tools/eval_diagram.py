#!/usr/bin/env python3
"""中文图表多维质量评分、内容保真回归与提示词冲突审计工具。

用法：
    python3 tools/eval_diagram.py diagram.html [--case <id>] [--mobile] [--require-embedded] [--render <dir>]
    python3 tools/eval_diagram.py dir/ [--suite evals/regression-prompts.json] [--mobile] [--json]
    python3 tools/eval_diagram.py --audit-prompts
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
DEFAULT_SUITE = ROOT / "evals/regression-prompts.json"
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
SCRIPT_STYLE_RE = re.compile(r"<(?:script|style)\b[^>]*>.*?</(?:script|style)>", re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")

# 跨文件提示词冲突审计规则（拦截新旧设计规则打架）
PROMPT_CONFLICT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("禁止强推左上角微框或 32px 数字水印", re.compile(r"左上角标签\s*→|链路编号水印.*?32px")),
    ("禁止在中文规范中要求 0.3em 标语式大字距", re.compile(r"(?:中文|汉字|眉题|泳道|分区)[^。\n]{0,24}(?:0\.3em|letter-spacing\s*0\.3em)")),
    ("禁止在中文箭头标签要求 0.12em 拉宽字距", re.compile(r"中文[^。\n]{0,20}(?:letter-spacing\s*0\.12em|·\s*0\.12em)")),
    ("禁止与 primitives-core 净空规则冲突的“遮罩骑线”写法", re.compile(r"遮罩骑线|骑在线上")),
    ("禁止把默认中文标题写成 Noto Serif SC", re.compile(r"默认（标题\s*Noto Serif SC")),
    ("禁止把默认焦点色写成靛蓝 / 靛紫 / #4f46e5", re.compile(r"#4f46e5|#818cf8|靛蓝焦点|现代靛蓝|以靛蓝")),
    ("禁止要求中文纵轴标题 rotate(-90) 竖排", re.compile(r"竖排轴题|竖排轴标题")),
    ("禁止默认要求宋体/衬线写旁注", re.compile(r"旁注\s*Noto Serif SC|宋体正体文本")),
    ("禁止要求用等宽字体排图表数值", re.compile(r"mono 用于端口、命令、URL、数值")),
]


def normalize_text(text: str) -> str:
    """提取可见文本并去除空白与大小写差异，用于 must_include 保真比对。"""
    stripped = SCRIPT_STYLE_RE.sub(" ", text)
    plain = TAG_RE.sub(" ", stripped)
    return re.sub(r"\s+", "", plain).casefold()


def load_suite_cases(suite_path: Path) -> dict[str, dict]:
    if not suite_path.is_file():
        return {}
    data = json.loads(suite_path.read_text(encoding="utf-8"))
    return {c["id"]: c for c in data.get("cases", []) if "id" in c}


def check_must_include(html: str, case: dict) -> list[str]:
    norm = normalize_text(html)
    missing = []
    for token in case.get("must_include", []):
        parts = [p.strip() for p in re.split(r"[/｜|]", token) if p.strip()]
        if not parts:
            continue
        if not any(re.sub(r"\s+", "", p).casefold() in norm for p in parts):
            missing.append(token)
    return missing


def craft_checks(html: str) -> tuple[list[str], list[str]]:
    """检查现代中文视觉契约的核心启发式项（返回 errors, notes）。"""
    errors: list[str] = []
    notes: list[str] = []

    stretched = []
    rotated_cjk = []
    for attrs, body in TEXT_TAG_RE.findall(html):
        plain = TAG_RE.sub("", body).strip()
        if not plain or plain == "图例" or not CJK_RE.search(plain):
            continue
        m = TRACKING_RE.search(attrs)
        if m and float(m.group(1)) >= 0.10:
            stretched.append(f"{plain} ({m.group(1)}em)")
        if re.search(r"rotate\(\s*-?90\b", attrs):
            rotated_cjk.append(plain[:16])
    if stretched:
        errors.append(f"中文大字距（违背自然字距规范）：{', '.join(stretched[:4])}")
    if rotated_cjk:
        errors.append(f"中文轴题被旋转 90°（国内图表单位应横排置于轴顶）：{', '.join(rotated_cjk[:4])}")

    visible_html = SCRIPT_STYLE_RE.sub(" ", html)
    visible_html = re.sub(r"<!--.*?-->", " ", visible_html, flags=re.S)
    if re.search("[\u300c\u300d\u300e\u300f]", TAG_RE.sub(" ", visible_html)):
        errors.append("可见文本出现港台 / 日文直角引号（大陆国标引号应使用 “ ”）")

    if CSS_SERIF_H1_RE.search(html):
        notes.append("页面 H1 仍使用 --font-serif，新图默认应使用无衬线 600")

    micro_badges = len(MICRO_BADGE_RE.findall(html))
    if micro_badges >= 4:
        notes.append(f"检测到 {micro_badges} 个微型方框角标（rx=2, h≤14），建议去 Visio 化、改以中文排版为主角")

    if "diagram-container" not in html:
        notes.append("缺少 .diagram-container 局部横向滚动容器，窄屏可能整页溢出")

    return errors, notes


def evaluate_mobile_metrics(after: dict, has_cjk: bool) -> bool:
    """安全校验 reading_check 指标，正确处理不含汉字时 minCjkScreenPx 为 None 的边界。"""
    doc_width = after.get("documentWidth")
    if not isinstance(doc_width, (int, float)) or doc_width > 360:
        return False
    if after.get("clippedElements"):
        return False
    min_cjk = after.get("minCjkScreenPx")
    if has_cjk:
        return isinstance(min_cjk, (int, float)) and min_cjk >= 10
    return min_cjk is None or (isinstance(min_cjk, (int, float)) and min_cjk >= 10)


def run_mobile_check(path: Path, has_cjk: bool) -> dict:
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
    return {"ok": evaluate_mobile_metrics(after, has_cjk), "metrics": after}


def render_png(path: Path, render_dir: Path) -> str:
    render_dir.mkdir(parents=True, exist_ok=True)
    out = render_dir / f"{path.stem}.png"
    proc = subprocess.run(
        [sys.executable, str(SKILL / "scripts/export.py"), str(path), "--format", "png", "--scale", "1", "--no-check", "-o", str(out)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout).strip())
    return str(out)


def audit_prompts(root: Path = ROOT) -> list[str]:
    """跨文件扫描中文提示词体系，捕获新旧设计规则冲突。"""
    candidates = [root / "overlay/replace/SKILL.md"]
    for sub in ("overlay/replace/references", "overlay/add/references"):
        d = root / sub
        if d.is_dir():
            candidates.extend(sorted(d.glob("*.md")))
    findings: list[str] = []
    for path in candidates:
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            # 跳过反模式/对比说明行（明确写“不要”“禁止”“违背”“廉价”）
            if any(k in line for k in ("不要", "禁止", "不再", "杜绝", "反模式", "廉价", "标语风", "骑线标签塞进", "换回")):
                continue
            for label, pat in PROMPT_CONFLICT_PATTERNS:
                if pat.search(line):
                    findings.append(f"{rel}:{lineno} [{label}] {line.strip()[:80]}")
    return findings


def evaluate_file(
    path: Path,
    mobile: bool = False,
    require_embedded: bool = False,
    case: dict | None = None,
    render_dir: Path | None = None,
) -> dict:
    html = path.read_text(encoding="utf-8")
    has_cjk = bool(CJK_RE.search(html))
    struct_errors, struct_warnings = skill_check.verify(path, mode="diagram")
    craft_errors, craft_notes = craft_checks(html)
    embedded = bool(EMBED_RE.search(html))
    if require_embedded and has_cjk and not embedded:
        struct_errors.append("交付件含汉字但未内嵌字体子集")

    missing_facts = check_must_include(html, case) if case else []
    if missing_facts:
        struct_errors.append(f"缺少回归题要求内容（must_include）：{', '.join(missing_facts)}")

    mobile_result = run_mobile_check(path, has_cjk) if mobile else None
    mobile_ok = True if mobile_result is None else mobile_result["ok"]
    rendered_path = render_png(path, render_dir) if render_dir else None
    passed = not struct_errors and not craft_errors and mobile_ok
    return {
        "file": str(path),
        "case_id": case["id"] if case else None,
        "passed": passed,
        "embedded_fonts": embedded,
        "struct_errors": struct_errors,
        "struct_warnings": struct_warnings,
        "craft_errors": craft_errors,
        "craft_notes": craft_notes,
        "missing_facts": missing_facts,
        "visual_expectations": case.get("visual_expectations", []) if case else [],
        "mobile": mobile_result,
        "rendered_png": rendered_path,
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
    parser.add_argument("targets", nargs="*", type=Path, help="要评估的 HTML 文件或目录")
    parser.add_argument("--audit-prompts", action="store_true", help="运行跨文件提示词新旧规则冲突审计")
    parser.add_argument("--suite", type=Path, default=DEFAULT_SUITE, help="回归题库 JSON 路径")
    parser.add_argument("--case", help="显式指定题库中的 case id（单文件评估）")
    parser.add_argument("--mobile", action="store_true", help="同时运行 360px 窄屏 reading_check")
    parser.add_argument("--require-embedded", action="store_true", help="要求已运行 embed_fonts.py")
    parser.add_argument("--render", type=Path, help="导出 PNG 截图到此目录以便目视审查")
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args()

    if args.audit_prompts:
        findings = audit_prompts(ROOT)
        if args.json:
            print(json.dumps({"passed": not findings, "findings": findings}, ensure_ascii=False, indent=2))
        elif findings:
            print(f"FAIL 提示词冲突审计：发现 {len(findings)} 处潜在冲突")
            for f in findings:
                print(f"  - {f}")
        else:
            print("OK 提示词冲突审计：0 冲突")
        if findings:
            return 1
        if not args.targets:
            return 0

    if not args.targets:
        parser.error("请提供要评估的 HTML 文件/目录，或使用 --audit-prompts")

    cases = load_suite_cases(args.suite)
    files = collect_targets(args.targets)
    results = []
    for f in files:
        matched_case = cases.get(args.case) if args.case else cases.get(f.stem)
        results.append(
            evaluate_file(
                f,
                mobile=args.mobile,
                require_embedded=args.require_embedded,
                case=matched_case,
                render_dir=args.render,
            )
        )

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            status = "PASS" if r["passed"] else "FAIL"
            name = Path(r["file"]).name
            font_tag = "已内嵌" if r["embedded_fonts"] else "未内嵌"
            case_tag = f" · 题库 {r['case_id']}" if r["case_id"] else ""
            mobile_tag = ""
            if r["mobile"]:
                m = r["mobile"]
                if m["ok"]:
                    px = m["metrics"].get("minCjkScreenPx")
                    mobile_tag = f" · 360px 最小汉字 {px}px" if px is not None else " · 360px 正常"
                else:
                    mobile_tag = " · 360px 阅读未通过"
            print(f"{status} {name}（{font_tag}{case_tag}{mobile_tag}）")
            for err in r["struct_errors"] + r["craft_errors"]:
                print(f"  - {err}")
            for note in r["craft_notes"]:
                print(f"  ~ {note}")
            if r["rendered_png"]:
                print(f"  → PNG: {r['rendered_png']}")
        ok_count = sum(1 for r in results if r["passed"])
        print(f"评估完成：{ok_count}/{len(results)} 通过")
    return 0 if all(r["passed"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
