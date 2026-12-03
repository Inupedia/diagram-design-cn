#!/usr/bin/env python3
"""将 overlay 内默认色板迁到现代中文默认色板（纯净中性墨 + 轻表面 + 现代靛蓝焦点）。

只改文字色值与 rgba 基色，不碰几何、文案与中文主题皮肤（zhongguohong / xinzhongshi）。
用法：python3 tools/retheme_palette.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "overlay"

# 旧 → 新（按长度降序替换，避免部分命中）
REPLACEMENTS: list[tuple[str, str]] = [
    ("rgba(228,232,240,", "rgba(236,238,244,"),
    ("rgba(228, 232, 240,", "rgba(236, 238, 244,"),
    ("rgba(154,163,189,", "rgba(156,163,181,"),
    ("rgba(154, 163, 189,", "rgba(156, 163, 181,"),
    ("rgba(137,146,166,", "rgba(104,112,130,"),
    ("rgba(137, 146, 166,", "rgba(104, 112, 130,"),
    ("rgba(139, 163, 255,", "rgba(129, 140, 248,"),
    ("rgba(139,163,255,", "rgba(129,140,248,"),
    ("rgba(122,130,156,", "rgba(124,132,153,"),
    ("rgba(122, 130, 156,", "rgba(124, 132, 153,"),
    ("rgba(10,14,24,", "rgba(12,14,20,"),
    ("rgba(10, 14, 24,", "rgba(12, 14, 20,"),
    ("rgba(90,100,120,", "rgba(82,88,102,"),
    ("rgba(90, 100, 120,", "rgba(82, 88, 102,"),
    ("rgba(28,36,54,", "rgba(20,23,31,"),
    ("rgba(28, 36, 54,", "rgba(20, 23, 31,"),
    ("rgba(29,78,216,", "rgba(79,70,229,"),
    ("rgba(29, 78, 216,", "rgba(79, 70, 229,"),
    ("#eef1f6", "#f6f7f9"),
    ("#EEF1F6", "#F6F7F9"),
    ("#e4e8f0", "#eceef4"),
    ("#E4E8F0", "#ECEEF4"),
    ("#1c2436", "#14171f"),
    ("#1C2436", "#14171F"),
    ("#5a6478", "#525866"),
    ("#5A6478", "#525866"),
    ("#8992a6", "#687082"),
    ("#8992A6", "#687082"),
    ("#1d4ed8", "#4f46e5"),
    ("#1D4ED8", "#4F46E5"),
    ("#0a0e18", "#0c0e14"),
    ("#0A0E18", "#0C0E14"),
    ("#8ba3ff", "#818cf8"),
    ("#8BA3FF", "#818CF8"),
    ("#9aa3bd", "#9ca3b5"),
    ("#9AA3BD", "#9CA3B5"),
    ("#7a829c", "#7c8499"),
    ("#7A829C", "#7C8499"),
]

SKIP_NAME_PARTS = ("zhongguohong", "xinzhongshi")


def should_skip(path: Path) -> bool:
    name = path.name.lower()
    return any(part in name for part in SKIP_NAME_PARTS)


def retheme_text(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    return text


def main() -> None:
    changed = 0
    scanned = 0
    for path in sorted(OVERLAY.rglob("*")):
        if not path.is_file() or should_skip(path):
            continue
        if path.suffix.lower() not in {".html", ".md", ".json", ".css", ".svg", ".txt"}:
            continue
        scanned += 1
        original = path.read_text(encoding="utf-8")
        updated = retheme_text(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"OK retheme: scanned={scanned} changed={changed}")


if __name__ == "__main__":
    main()
