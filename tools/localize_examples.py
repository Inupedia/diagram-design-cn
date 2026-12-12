#!/usr/bin/env python3
"""国内化机械规范器：把示例 HTML 与中文文档中可机械判定的“非国内写法”统一掉。

上游同步引入新示例或新文档后可再跑一遍（幂等）：

    python3 tools/localize_examples.py            # 改写 overlay 与仓库级中文资源
    python3 tools/localize_examples.py --check    # 只报告，不写入（CI / 自检）

做三件事（全部幂等，只动可机械判定的部分，内容改写仍靠人工）：

1. **数字与中文不走等宽**：SVG `<text>` / `<tspan>` 若声明 Geist Mono，而内容是
   数值（柱值、刻度、日期、百分比、周次）或含汉字，改为中文无衬线字面栈并去掉字距。
   等宽只留给代码、端口、URL、字段类型、位偏移等纯技术串。终端皮肤与新中式皮肤不动。
2. **大陆标点**：「」→ “”，『』→ ‘’（GB/T 15834，港台 / 日文直角引号不作默认）。
3. **数值范围号**：可见文字里数字之间的英文连接号 `–` 改为浪纹线 `～`
   （`18–21 点` → `18～21 点`）；四位年份起止改为一字线 `—`（`2025—2026`）。
   代码块、HTML 注释与等宽技术串不动。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SANS_LITERAL = "'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
CJK = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")
NUMERIC = re.compile(
    r"""^\s*
    (?:[+\-−±~～≈<>≤≥]\s*)?
    (?:[¥$]\s*)?
    \d[\d\s.,:/%+\-−–—~～×x·]*
    (?:\s*(?:ms|s|h|d|m|k|K|M|G|w|W|pp|bps|元|万|亿|千|人|次|个|天|周|月|年|日|时|点|分钟|小时|秒|分|倍|%))?
    \s*$""",
    re.VERBOSE,
)
SHORT_ORDINAL = re.compile(r"^\s*(?:[WQHwqh]\d{1,2}|#\d{1,3}|第\s*\d+\s*[周天期季])\s*$")
TAG_RE = re.compile(r"<(text|tspan)\b([^>]*)>", re.S)
FONT_ATTR = re.compile(r'\sfont-family="([^"]*)"')
SPACING_ATTR = re.compile(r'\sletter-spacing="[^"]*"')

SKIP_NAME_PARTS = ("xinzhongshi", "terminal", "icons.html")

QUOTES = str.maketrans({"「": "“", "」": "”", "『": "‘", "』": "’"})


def inner_text(source: str, start: int, tag: str) -> str:
    """取 <text>/<tspan> 的纯文字（剥去子标签）。"""
    depth, pos = 1, start
    pattern = re.compile(rf"<(/?){tag}\b[^>]*>", re.S)
    while depth:
        m = pattern.search(source, pos)
        if not m:
            return ""
        depth += -1 if m.group(1) else 1
        pos = m.end()
        end = m.start()
    return re.sub(r"<[^>]+>", "", source[start:end])


def is_mono(attrs: str) -> bool:
    m = FONT_ATTR.search(attrs)
    return bool(m and "mono" in m.group(1).lower())


def wants_sans(text: str) -> bool:
    text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    if not text.strip():
        return False
    return bool(CJK.search(text) or NUMERIC.match(text) or SHORT_ORDINAL.match(text))


def fix_fonts(source: str) -> tuple[str, int]:
    out, last, changed = [], 0, 0
    for m in TAG_RE.finditer(source):
        tag, attrs = m.group(1), m.group(2)
        if not is_mono(attrs):
            continue
        if attrs.rstrip().endswith("/"):
            continue
        text = inner_text(source, m.end(), tag)
        if not wants_sans(text):
            continue
        new_attrs = FONT_ATTR.sub(f' font-family="{SANS_LITERAL}"', attrs, count=1)
        new_attrs = SPACING_ATTR.sub("", new_attrs)
        out.append(source[last : m.start()])
        out.append(f"<{tag}{new_attrs}>")
        last = m.end()
        changed += 1
    out.append(source[last:])
    return "".join(out), changed


RANGE_YEAR = re.compile(r"(?<![\d.])((?:19|20)\d{2})\s*[–]\s*((?:19|20)\d{2})(?![\d.])")
RANGE_NUM = re.compile(r"(?<=\d)\s?[–]\s?(?=\d)")


def fix_ranges_in_text(segment: str) -> str:
    segment = RANGE_YEAR.sub(r"\1—\2", segment)
    return RANGE_NUM.sub("～", segment)


def fix_ranges_html(source: str) -> str:
    """只改可见文字节点与 title/desc/alt/aria 属性；跳过注释、style、script 与等宽文字。"""
    protected = re.compile(
        r"<!--.*?-->|<style\b.*?</style>|<script\b.*?</script>"
        r"|<(?:text|tspan)\b[^>]*font-family=\"[^\"]*[Mm]ono[^\"]*\"[^>]*>[^<]*",
        re.S,
    )
    pieces, last = [], 0
    for m in protected.finditer(source):
        pieces.append(_ranges_unprotected(source[last : m.start()]))
        pieces.append(m.group(0))
        last = m.end()
    pieces.append(_ranges_unprotected(source[last:]))
    return "".join(pieces)


def _ranges_unprotected(chunk: str) -> str:
    # 文字节点：> ... <
    chunk = re.sub(r">([^<]+)<", lambda m: ">" + fix_ranges_in_text(m.group(1)) + "<", chunk)
    # 可读属性
    return re.sub(
        r'(\s(?:title|alt|aria-label|data-label)=")([^"]*)(")',
        lambda m: m.group(1) + fix_ranges_in_text(m.group(2)) + m.group(3),
        chunk,
    )


def fix_markdown(source: str) -> str:
    """Markdown：范围号与引号都跳过围栏代码块与行内代码（反例要能原样写进文档）。"""
    parts = re.split(r"(```.*?```|`[^`\n]*`)", source, flags=re.S)
    return "".join(
        p if p.startswith("`") else fix_ranges_in_text(p).translate(QUOTES) for p in parts
    )


def html_targets() -> list[Path]:
    files = sorted((ROOT / "overlay").rglob("*.html"))
    files.append(ROOT / "tools/gallery_template.html")
    return [p for p in files if not any(s in p.name for s in SKIP_NAME_PARTS)]


def doc_targets() -> list[Path]:
    files = sorted((ROOT / "overlay").rglob("*.md"))
    files += sorted((ROOT / "overlay").rglob("*.json"))
    files += sorted((ROOT / "commands").glob("*.md")) + sorted((ROOT / "prompts").glob("*.md"))
    files += sorted((ROOT / "docs").glob("*.md"))
    files += sorted((ROOT / ".agents").rglob("*.md"))
    files += [ROOT / "README.md", ROOT / "evals/regression-prompts.json"]
    return [
        p
        for p in files
        if p.is_file() and p.name not in {"localization.lock.json", "metrics.json"}
    ]


def code_targets() -> list[Path]:
    files = sorted((ROOT / "overlay/add/scripts").rglob("*.py"))
    files += sorted((ROOT / "tools").glob("*.py")) + sorted((ROOT / "tests").glob("*.py"))
    return [p for p in files if p.name not in {"localize_examples.py", "gen_metrics.py"}]


def process(path: Path, kind: str) -> tuple[str, str, dict[str, int]]:
    original = path.read_bytes().decode("utf-8")
    text, stats = original, {}
    if kind == "html":
        text, stats["fonts"] = fix_fonts(text)
        text = fix_ranges_html(text)
    elif kind == "doc" and path.suffix == ".md":
        return original, fix_markdown(text), stats
    text = text.translate(QUOTES)
    return original, text, stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="只报告不写入；有待改项时退出 1")
    args = parser.parse_args()
    pending, fonts = [], 0
    for kind, files in (("html", html_targets()), ("doc", doc_targets()), ("code", code_targets())):
        for path in files:
            original, text, stats = process(path, kind)
            fonts += stats.get("fonts", 0)
            if text != original:
                pending.append(path.relative_to(ROOT).as_posix())
                if not args.check:
                    path.write_bytes(text.encode("utf-8"))
    verb = "待规范" if args.check else "已规范"
    print(f"{verb} {len(pending)} 个文件（等宽→黑体 {fonts} 处）")
    if args.check and pending:
        for rel in pending[:40]:
            print("  " + rel)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
