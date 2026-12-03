#!/usr/bin/env python3
"""将 overlay 内所有非皮肤/非终端示例页批量升级到现代中文设计壳层：

1. 页面 H1 统一为无衬线 600（自然字距），移除旧版 .frame padding-left: 4% 偏移；
2. 中文 .eyebrow 与 SVG 内含汉字的 <text> 回归自然字距（移除 ≥0.10em 的标语式拉宽，保留「图例」）；
3. 为缺少 .diagram-container 的示例补齐局部横向滚动包装与窄屏/打印适配规则。

不改动任何主题皮肤（xinzhongshi / zhongguohong）或终端皮肤（terminal），也不破坏 SVG 几何坐标与动效契约。
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = [ROOT / "overlay/replace/assets", ROOT / "overlay/add/assets"]
SKIP_PARTS = ("xinzhongshi", "zhongguohong", "terminal")

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TEXT_TAG_RE = re.compile(r"(<text\b[^>]*>)(.*?)(</text>)", re.S)
TRACKING_ATTR_RE = re.compile(r'\s*letter-spacing="([\d.]+)em"')

RESPONSIVE_CSS = """    .diagram-container { width: 100%; overflow-x: auto; padding: 2px 0; }
    .scroll-hint { display: none; }
    @media screen and (max-width: 600px) {
      body { padding: 1.5rem 1rem; align-items: flex-start; }
      .scroll-hint { display: block; color: var(--color-muted); font-size: 0.75rem; margin: 0 0 0.5rem; }
    }
    @media print {
      .diagram-container { overflow-x: visible; }
      svg { min-width: 0; }
    }
"""


def modernize_html(html: str, is_animated: bool) -> str:
    out = html

    # 1. Remove legacy padding-left: 4% on .frame and ensure min-width: 0
    out = re.sub(
        r"(\.frame\s*\{[^}]*?)\s*padding-left:\s*4%;",
        r"\1 min-width: 0;",
        out,
    )

    # 2. Modernize .eyebrow / .header-eyebrow Chinese letter-spacing to normal
    def fix_eyebrow_block(m: re.Match) -> str:
        block = m.group(0)
        return re.sub(r"letter-spacing:\s*0\.[123]\d*em;", "letter-spacing: normal;", block)

    out = re.sub(r"\.(?:header-)?eyebrow\s*\{[^}]*\}", fix_eyebrow_block, out)

    # 3. Modernize h1 from serif 400 to sans 600
    def fix_h1_block(m: re.Match) -> str:
        block = m.group(0)
        if "var(--font-serif)" not in block:
            return block
        block = block.replace("var(--font-serif)", "var(--font-sans)")
        block = re.sub(r"font-weight:\s*400;", "font-weight: 600;", block)
        block = re.sub(
            r"font-size:\s*clamp\(1\.5rem,\s*2\.4vw\s*\+\s*0\.75rem,\s*2rem\);",
            "font-size: clamp(1.75rem, 1.5rem + 1vw, 2.25rem);",
            block,
        )
        block = re.sub(r"line-height:\s*1\.15;", "line-height: 1.25;", block)
        block = re.sub(r"margin-bottom:\s*3rem;", "margin-bottom: 1.5rem;", block)
        return block

    out = re.sub(r"(?:^|\n)[ \t]*h1\s*\{[^}]*\}", fix_h1_block, out)

    # 4. Remove stretched letter-spacing (>=0.10em) on SVG <text> containing CJK (except "图例")
    def fix_svg_text(m: re.Match) -> str:
        open_tag, body, close_tag = m.groups()
        plain = re.sub(r"<[^>]+>", "", body).strip()
        if not plain or plain == "图例" or not CJK_RE.search(plain):
            return m.group(0)
        tm = TRACKING_ATTR_RE.search(open_tag)
        if tm and float(tm.group(1)) >= 0.10:
            open_tag = TRACKING_ATTR_RE.sub("", open_tag)
        return open_tag + body + close_tag

    out = TEXT_TAG_RE.sub(fix_svg_text, out)

    # 5. Add responsive .diagram-container scroller if missing (skip animated files whose root wraps svg)
    if "diagram-container" not in out and not is_animated and "</style>" in out:
        # Only wrap single-SVG pages cleanly
        if out.count("<svg ") == 1 and out.count("</svg>") == 1:
            out = out.replace("  </style>", RESPONSIVE_CSS + "  </style>", 1)
            out = re.sub(
                r"(<svg\b[^>]*>.*?</svg>)",
                r'<p class="scroll-hint">左右滑动可看全图</p>\n    <div class="diagram-container">\n    \1\n    </div>',
                out,
                count=1,
                flags=re.S,
            )

    return out


def main() -> None:
    scanned = 0
    changed = 0
    for base in DIRS:
        if not base.exists():
            continue
        for path in sorted(base.glob("example-*.html")):
            name = path.name.lower()
            if any(part in name for part in SKIP_PARTS):
                continue
            scanned += 1
            before = path.read_text(encoding="utf-8")
            after = modernize_html(before, is_animated="-animated" in name)
            if after != before:
                path.write_text(after, encoding="utf-8")
                changed += 1
    print(f"OK modernize_gallery_pages: scanned={scanned} changed={changed}")


if __name__ == "__main__":
    main()
