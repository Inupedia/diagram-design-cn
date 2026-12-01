#!/usr/bin/env python3
"""从随包字体生成字宽表 overlay/add/fonts/metrics.json（需要 fonttools + brotli）。

字体文件变化后重跑；CI 用 --check 校验表与字体一致。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "overlay" / "add" / "fonts"
OUT = FONTS / "metrics.json"
FACES = {
    "sans": {400: "noto-sans-sc-400.woff2", 500: "noto-sans-sc-500.woff2", 600: "noto-sans-sc-600.woff2"},
    "serif": {400: "noto-serif-sc-400.woff2", 600: "noto-serif-sc-600.woff2"},
    "mono": {400: "geist-mono-400.woff2", 500: "geist-mono-500.woff2", 600: "geist-mono-600.woff2"},
}
# 逐字记录的范围：ASCII、拉丁补充、常用符号与全角标点；汉字统一记一个宽度。
EXPLICIT = (
    [chr(c) for c in range(0x20, 0x7F)]
    + [chr(c) for c in range(0xA0, 0x180)]
    + list("–—‘’“”…·•→←↑↓×÷±≤≥≈≠°‰€¥£©®™")
    + list("，。、；：？！（）《》【】「」『』〈〉〔〕　～")
)


def table() -> dict:
    data: dict = {"units": 1000, "faces": {}}
    for role, weights in FACES.items():
        for weight, name in weights.items():
            font = TTFont(str(FONTS / name))
            upem = font["head"].unitsPerEm
            cmap = font.getBestCmap()
            hmtx = font["hmtx"]
            widths = {}
            for char in EXPLICIT:
                glyph = cmap.get(ord(char))
                if glyph:
                    widths[char] = round(hmtx[glyph][0] * 1000 / upem)
            han = cmap.get(ord("中"))
            entry = {
                "file": name,
                "han": round(hmtx[han][0] * 1000 / upem) if han else None,
                "fallback": round(sum(widths.values()) / max(len(widths), 1)),
                "widths": widths,
            }
            data["faces"][f"{role}-{weight}"] = entry
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = json.dumps(table(), ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("FAIL fonts/metrics.json 与字体不一致，运行 python3 tools/gen_metrics.py")
            return 1
        print("OK fonts/metrics.json")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"已写出 {OUT.relative_to(ROOT)}（{OUT.stat().st_size // 1024} KB）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
