#!/usr/bin/env python3
"""将 overlay 内默认色板从「淡紫 AI 纸面」迁到冷纸 + 单点钴蓝。

只改文字色值与 rgba 基色，不碰几何、文案与中文主题皮肤（zhongguohong / xinzhongshi）。
用法：python3 tools/retheme_palette.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "overlay"

# 旧 → 新（按长度降序替换，避免部分命中）
REPLACEMENTS: list[tuple[str, str]] = [
    ("rgba(224,228,255,", "rgba(228,232,240,"),
    ("rgba(162,169,206,", "rgba(154,163,189,"),
    ("rgba(143,148,171,", "rgba(137,146,166,"),
    ("rgba(125, 152, 255,", "rgba(139, 163, 255,"),
    ("rgba(125,152,255,", "rgba(139,163,255,"),
    ("rgba(10,13,27,", "rgba(10,14,24,"),
    ("rgba(86,94,126,", "rgba(90,100,120,"),
    ("rgba(41,49,79,", "rgba(28,36,54,"),
    ("rgba(26,77,217,", "rgba(29,78,216,"),
    ("#f3f2ff", "#eef1f6"),
    ("#F3F2FF", "#EEF1F6"),
    ("#e0e4ff", "#e4e8f0"),
    ("#E0E4FF", "#E4E8F0"),
    ("#29314f", "#1c2436"),
    ("#29314F", "#1C2436"),
    ("#565e7e", "#5a6478"),
    ("#565E7E", "#5A6478"),
    ("#8f94ab", "#8992a6"),
    ("#8F94AB", "#8992A6"),
    ("#1a4dd9", "#1d4ed8"),
    ("#1A4DD9", "#1D4ED8"),
    ("#217e7b", "#0f766e"),
    ("#217E7B", "#0F766E"),
    ("#0a0d1b", "#0a0e18"),
    ("#0A0D1B", "#0A0E18"),
    ("#7d98ff", "#8ba3ff"),
    ("#7D98FF", "#8BA3FF"),
    ("#a2a9ce", "#9aa3bd"),
    ("#A2A9CE", "#9AA3BD"),
    ("#787fa2", "#7a829c"),
    ("#787FA2", "#7A829C"),
    ("#55b8b4", "#2dd4bf"),
    ("#55B8B4", "#2DD4BF"),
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
            print(f"updated {path.relative_to(ROOT)}")
    print(f"OK retheme: scanned={scanned} changed={changed}")


if __name__ == "__main__":
    main()
