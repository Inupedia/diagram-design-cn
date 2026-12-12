#!/usr/bin/env python3
"""将 overlay 及仓库级展示资源的默认色板迁到“国内主流产品设计语言”色板。

国内科技蓝焦点 + 冷灰中性墨 + 国内图表工具色感的系列色。只改色值与 rgba 基色，
不碰几何、文案、透明度，也不碰中文主题皮肤（zhongguohong / xinzhongshi）与
随包预设皮肤表（blueprint / graphite / mono-print）。

用法：python3 tools/retheme_palette.py [--dry-run]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 旧 → 新（色值以角色计，新值即 overlay/add/styles/default.json）
PALETTE: list[tuple[str, str, str]] = [
    # 角色            旧值        新值
    ("paper-2",      "#f6f7f9", "#f7f8fa"),
    ("ink",          "#14171f", "#1d2129"),
    ("muted",        "#525866", "#4e5969"),
    ("soft",         "#687082", "#646e7d"),
    ("accent",       "#4f46e5", "#1452e6"),
    ("link",         "#0f766e", "#0e7c86"),
    ("paper-dark",   "#eceef4", "#e9ebf0"),
    ("dark-bg",      "#0c0e14", "#141519"),
    ("muted-dark",   "#9ca3b5", "#a9aeb8"),
    ("soft-dark",    "#7c8499", "#858b97"),
    ("accent-dark",  "#818cf8", "#5b95ff"),
    ("link-dark",    "#2dd4bf", "#2cc4c4"),
    ("series-1",     "#3ba272", "#14a05a"),
    ("series-2",     "#ed7d31", "#e8740c"),
    ("series-3",     "#d9605b", "#f53f3f"),
    ("series-4",     "#5470c6", "#0fa5b5"),
    ("series-5",     "#9a6fb8", "#722ed1"),
    ("series-1-dark", "#5fbf93", "#3fc882"),
    ("series-2-dark", "#f2a267", "#ff9a3e"),
    ("series-3-dark", "#e78c88", "#ff6b6b"),
    ("series-4-dark", "#8498dc", "#3ccbd9"),
    ("series-5-dark", "#b795cf", "#a87ff0"),
]

SKIP_NAME_PARTS = (
    "zhongguohong",
    "xinzhongshi",
    "localization.lock",
    "example-preset-",
)
SKIP_PATHS = {
    "overlay/add/scripts/skins/blueprint.json",
    "overlay/add/scripts/skins/graphite.json",
    "overlay/add/scripts/skins/mono-print.json",
    "overlay/replace/references/presets/blueprint.md",
    "overlay/replace/references/presets/graphite.md",
    "overlay/replace/references/presets/mono-print.md",
    "tools/eval_diagram.py",
}
TARGETS = [
    ROOT / "overlay",
    ROOT / "tools",
    ROOT / "tests",
    ROOT / "assets/readme",
    ROOT / "evals",
    ROOT / "e2e/fixtures",
]
SUFFIXES = {".html", ".md", ".json", ".css", ".svg", ".txt", ".py", ".mmd"}


def rgb(hex_value: str) -> tuple[int, int, int]:
    return tuple(int(hex_value[i : i + 2], 16) for i in (1, 3, 5))  # type: ignore[return-value]


def build_rules() -> list[tuple[re.Pattern[str], str]]:
    rules: list[tuple[re.Pattern[str], str]] = []
    for _role, old, new in PALETTE:
        rules.append((re.compile(re.escape(old), re.IGNORECASE), new))
        (r0, g0, b0), (r1, g1, b1) = rgb(old), rgb(new)
        # rgba(r,g,b,  /  rgba(r, g, b,  /  rgb(r,g,b)
        pattern = re.compile(
            rf"(rgba?\(\s*){r0}(\s*,\s*){g0}(\s*,\s*){b0}(?=\s*[,)])"
        )
        rules.append((pattern, rf"\g<1>{r1}\g<2>{g1}\g<3>{b1}"))
    return rules


RULES = build_rules()


def should_skip(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    if rel in SKIP_PATHS or rel == "tools/retheme_palette.py":
        return True
    if "/output/" in rel and rel.startswith("evals/"):
        return True
    return any(part in path.name.lower() for part in SKIP_NAME_PARTS)


def retheme_text(text: str) -> str:
    # 两阶段替换，避免新值恰好等于另一条旧值时的链式替换
    tokens: list[str] = []
    for index, (pattern, replacement) in enumerate(RULES):
        def stash(match: re.Match[str], rep=replacement) -> str:
            tokens.append(match.expand(rep))
            return f"\x00{len(tokens) - 1}\x00"

        text = pattern.sub(stash, text)
    return re.sub(r"\x00(\d+)\x00", lambda m: tokens[int(m.group(1))], text)


def main() -> None:
    dry = "--dry-run" in sys.argv
    changed = scanned = 0
    for base in TARGETS:
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in SUFFIXES:
                continue
            if should_skip(path):
                continue
            scanned += 1
            original = path.read_bytes().decode("utf-8")
            updated = retheme_text(original)
            if updated != original:
                changed += 1
                if dry:
                    print("would change", path.relative_to(ROOT))
                else:
                    path.write_bytes(updated.encode("utf-8"))
    print(f"OK retheme: scanned={scanned} changed={changed}{' (dry-run)' if dry else ''}")


if __name__ == "__main__":
    main()
