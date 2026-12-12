#!/usr/bin/env python3
"""将分步动效示例 HTML 录制为适合 GitHub README 直接播放的轻量循环 GIF。"""

from __future__ import annotations

import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "skills/diagram-design-cn/assets"
OUT_DIR = ROOT / "assets/readme"

TARGETS = [
    ("example-exploded-ai-stack-animated.html", "motion-ai-stack.gif"),
    ("example-exploded-keyboard-animated.html", "motion-keyboard.gif"),
    ("example-axonometric-plan-warehouse-animated.html", "motion-warehouse.gif"),
]


def record_gif(page, html_path: Path, out_gif: Path) -> None:
    page.set_viewport_size({"width": 1080, "height": 1400})
    page.goto(html_path.resolve().as_uri(), wait_until="load")
    page.evaluate("() => document.fonts.ready")
    target = page.query_selector("svg")
    if target is None:
        raise RuntimeError(f"未找到 SVG：{html_path}")
    box = target.bounding_box()
    if not box:
        raise RuntimeError(f"SVG 无尺寸：{html_path}")

    step_count = int(page.get_attribute("[data-motion-root]", "data-step-count") or "6")
    # Trigger replay & pause via DOM click so we step deterministically from step 1..N
    page.evaluate("() => document.querySelector('[data-motion-action=\"replay\"]')?.click()")
    page.wait_for_timeout(120)
    page.evaluate("() => document.querySelector('[data-motion-action=\"pause\"]')?.click()")
    page.wait_for_timeout(80)

    frames: list[Image.Image] = []
    durations: list[int] = []

    def snap(ms: int) -> None:
        raw = page.screenshot(clip=box, full_page=True)
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        w, h = im.size
        target_w = 640
        target_h = max(1, round(h * (target_w / w)))
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        frames.append(im)
        durations.append(ms)

    for step_idx in range(1, step_count + 1):
        if step_idx > 1:
            page.evaluate("() => document.querySelector('[data-motion-action=\"next\"]')?.click()")
            for _ in range(3):
                page.wait_for_timeout(110)
                snap(95)
            page.wait_for_timeout(240)
            snap(620 if step_idx < step_count else 1600)
        else:
            page.wait_for_timeout(220)
            snap(650)

    paletted = [f.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for f in frames]
    paletted[0].save(
        out_gif,
        save_all=True,
        append_images=paletted[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    kb = out_gif.stat().st_size / 1024
    print(f"OK {out_gif.relative_to(ROOT)} ({len(frames)} frames, {kb:.1f} KB)")


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="ddcn-gifs-") as tmp:
        tmp_dir = Path(tmp)
        copies = []
        for src_name, gif_name in TARGETS:
            dst = tmp_dir / src_name
            shutil.copy2(ASSETS / src_name, dst)
            copies.append((dst, OUT_DIR / gif_name))
        subprocess.run(
            [sys.executable, str(ROOT / "skills/diagram-design-cn/scripts/embed_fonts.py"), *(str(c[0]) for c in copies)],
            check=True,
            capture_output=True,
        )
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(device_scale_factor=2)
            for dst, out_gif in copies:
                record_gif(page, dst, out_gif)
            browser.close()


if __name__ == "__main__":
    main()
