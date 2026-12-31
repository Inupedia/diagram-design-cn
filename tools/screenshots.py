"""按源内容哈希更新公开截图；默认跳过未变示例，支持 --only 与 --force。

导出的是图本身（SVG 节点）的 PNG，用于 README 画廊缩略图；与在线画廊的整页预览不同。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent
SKILL = PUBLIC / "skills/diagram-design-cn"

# 多构图设计标杆变体（同步导出到 screenshots/ 供 README 与画廊展示）
SHOWCASES = [
    ("explore", "assets/template-explore.html"),
    ("problem-investigation", "assets/example-problem-investigation.html"),
    ("timeline-route-strip", "assets/example-timeline-route-strip.html"),
    ("architecture-context-map", "assets/example-architecture-context-map.html"),
    ("punch-card", "assets/example-punch-card.html"),
    ("architecture-modular", "assets/example-architecture-modular.html"),
    ("architecture-spatial", "assets/example-architecture-spatial.html"),
    ("infographic-retro", "assets/example-infographic-retro.html"),
    ("preset-blueprint", "assets/example-preset-blueprint.html"),
    ("preset-mono-print", "assets/example-preset-mono-print.html"),
    ("preset-graphite", "assets/example-preset-graphite.html"),
    ("import-excalidraw", "assets/example-import-excalidraw.html"),
    ("import-drawio", "assets/example-import-drawio.html"),
    ("import-plantuml", "assets/example-import-plantuml.html"),
]


def fingerprint(path: Path) -> str:
    digest = hashlib.sha256(path.read_bytes())
    for helper in ("export.py", "export_png.py", "cn_hooks.py", "embed_fonts.py"):
        digest.update((SKILL / "scripts" / helper).read_bytes())
    digest.update(b"diagram-png-scale-1-v1")
    return digest.hexdigest()


def export(only=None, force=False):
    catalog = json.loads((SKILL / "references/catalog.json").read_text(encoding="utf-8"))
    items = [(item["id"], item["example"]) for item in catalog["types"]]
    for sc_id, sc_rel in SHOWCASES:
        if (SKILL / sc_rel).is_file():
            items.append((sc_id, sc_rel))
    available = {name for name, _ in items}
    if only and not set(only) <= available:
        raise ValueError("未知类型：" + str(sorted(set(only) - available)))
    directory = PUBLIC / "screenshots"
    directory.mkdir(exist_ok=True)
    manifest = directory / "source-hashes.json"
    cache = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    for name, rel_example in items:
        if only and name not in only:
            continue
        source = SKILL / rel_example
        if not source.is_file():
            raise FileNotFoundError(f"缺少示例 {source}")
        target = directory / (name + ".png")
        key = fingerprint(source)
        if not force and target.exists() and cache.get(name) == key:
            print("跳过未变示例 " + name)
            continue
        subprocess.run(
            [
                sys.executable,
                str(SKILL / "scripts/export.py"),
                str(source),
                "--format",
                "png",
                "--scale",
                "1",
                "--no-check",
                "-o",
                str(target),
            ],
            check=True,
        )
        cache[name] = key
        temporary = manifest.with_suffix(".json.tmp")
        temporary.write_bytes((json.dumps(cache, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        temporary.replace(manifest)
        print("已导出 " + name)
    return cache


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", nargs="+")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    try:
        export(args.only, args.force)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print("FAIL：" + str(exc))
        sys.exit(1)
