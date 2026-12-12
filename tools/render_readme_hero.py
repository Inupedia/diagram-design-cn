#!/usr/bin/env python3
"""将 SVG 排版骨架与真实渲染图表合成为浅色/深色双版 3D Z 轴 Hybrid README Hero PNG。"""

from __future__ import annotations

import base64
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "skills/diagram-design-cn/assets"
README_DIR = ROOT / "assets/readme"

CARDS = {
    "light": {
        "svg": README_DIR / "hero.svg",
        "out": README_DIR / "hero-light.png",
        "border": "rgba(29, 33, 41, 0.11)",
        "primary_border": "rgba(20, 82, 230, 0.28)",
        "front_border": "rgba(20, 82, 230, 0.36)",
        "shadow_back": "0 10px 26px rgba(15, 23, 42, 0.09), 0 2px 6px rgba(15, 23, 42, 0.05)",
        "shadow_mid": "0 18px 42px rgba(15, 23, 42, 0.13), 0 4px 10px rgba(15, 23, 42, 0.06)",
        "shadow_primary": "0 26px 56px rgba(15, 23, 42, 0.16), 0 6px 16px rgba(20, 82, 230, 0.10)",
        "shadow_front": "0 34px 70px rgba(15, 23, 42, 0.20), 0 8px 20px rgba(20, 82, 230, 0.14)",
        "specimens": [
            ("c1", ASSETS_DIR / "example-radar.html", "#ffffff"),
            ("c2", ASSETS_DIR / "example-axonometric-plan.html", "#ffffff"),
            ("c3", ASSETS_DIR / "example-mindmap.html", "#ffffff"),
            ("c4", ASSETS_DIR / "example-exploded.html", "#ffffff"),
        ],
    },
    "dark": {
        "svg": README_DIR / "source/hero-dark.svg",
        "out": README_DIR / "hero-dark.png",
        "border": "rgba(233, 235, 240, 0.13)",
        "primary_border": "rgba(91, 149, 255, 0.36)",
        "front_border": "rgba(91, 149, 255, 0.48)",
        "shadow_back": "0 12px 28px rgba(0, 0, 0, 0.42), 0 2px 8px rgba(0, 0, 0, 0.28)",
        "shadow_mid": "0 20px 46px rgba(0, 0, 0, 0.54), 0 4px 12px rgba(0, 0, 0, 0.34)",
        "shadow_primary": "0 28px 62px rgba(0, 0, 0, 0.66), 0 6px 18px rgba(91, 149, 255, 0.14)",
        "shadow_front": "0 36px 76px rgba(0, 0, 0, 0.74), 0 8px 22px rgba(91, 149, 255, 0.20)",
        "specimens": [
            ("c1", ASSETS_DIR / "example-radar-dark.html", "#141519"),
            ("c2", ASSETS_DIR / "example-axonometric-plan-dark.html", "#141519"),
            ("c3", ASSETS_DIR / "example-mindmap-dark.html", "#141519"),
            ("c4", ASSETS_DIR / "example-exploded-dark.html", "#141519"),
        ],
    },
}


def render_specimen(page, html_path: Path, out_png: Path) -> None:
    page.set_viewport_size({"width": 1200, "height": 760})
    page.goto(html_path.resolve().as_uri(), wait_until="load")
    page.evaluate("() => document.fonts.ready")
    for sel in (".diagram-container", "svg"):
        el = page.query_selector(sel)
        if el is not None:
            box = el.bounding_box()
            if box and box["width"] > 200 and box["height"] > 120:
                el.screenshot(path=str(out_png))
                return
    page.screenshot(path=str(out_png))


def to_data_uri(png_path: Path) -> str:
    b64 = base64.b64encode(png_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def strip_placeholder(svg_text: str) -> str:
    return re.sub(
        r'\s*<!-- right specimen stage placeholder.*?<g id="specimen-stage".*?</g>',
        "",
        svg_text,
        flags=re.S,
    )


def build_html(svg_text: str, uris: dict[str, str], cfg: dict) -> str:
    clean_svg = strip_placeholder(svg_text)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<style>
  :root {{
    --font-sans: 'Noto Sans SC', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif;
    --font-serif: 'Noto Serif SC', 'Songti SC', 'SimSun', serif;
    --font-mono: 'Geist Mono', 'Noto Sans SC', Consolas, ui-monospace, monospace;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1200px;
    height: 440px;
    overflow: hidden;
    background: transparent;
  }}
  .stage {{
    position: relative;
    width: 1200px;
    height: 440px;
    border-radius: 24px;
    overflow: hidden;
  }}
  .bg-svg {{
    position: absolute;
    inset: 0;
    width: 1200px;
    height: 440px;
  }}
  .deck {{
    position: absolute;
    left: 510px;
    top: 0;
    width: 690px;
    height: 440px;
    perspective: 1200px;
    perspective-origin: 50% 60%;
  }}
  .ambient-glow {{
    position: absolute;
    left: 140px;
    top: 90px;
    width: 420px;
    height: 280px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(20, 82, 230, 0.14) 0%, rgba(14, 124, 134, 0.06) 52%, transparent 76%);
    filter: blur(28px);
    pointer-events: none;
    z-index: 0;
  }}
  .card {{
    position: absolute;
    width: 278px;
    height: 224px;
    border-radius: 16px;
    overflow: hidden;
    border: 1.5px solid {cfg['border']};
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 8px;
    transform-origin: 50% 145%;
    transform-style: preserve-3d;
    backface-visibility: hidden;
  }}
  .card img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    object-position: center center;
    display: block;
  }}
  .card-1 img {{ transform: scale(1.42) translate(-12%, 4%); }}
  .card-2 img {{ transform: scale(1.24) translate(-10%, 2%); }}
  .card-3 img {{ transform: scale(1.06) translate(-4%, 0); }}
  /* Playing-card fan: 4 cards radiating cleanly with visible graphic on every card */
  .card-1 {{
    left: 44px;
    top: 132px;
    z-index: 1;
    background: {cfg['specimens'][0][2]};
    box-shadow: {cfg['shadow_back']};
    transform: translateZ(-24px) rotateX(6deg) rotateY(-6deg) rotateZ(-17deg);
  }}
  .card-2 {{
    left: 144px;
    top: 102px;
    z-index: 2;
    background: {cfg['specimens'][1][2]};
    box-shadow: {cfg['shadow_mid']};
    transform: translateZ(12px) rotateX(5deg) rotateY(-5deg) rotateZ(-6deg);
  }}
  .card-3 {{
    left: 248px;
    top: 98px;
    z-index: 3;
    background: {cfg['specimens'][2][2]};
    border-color: {cfg['primary_border']};
    box-shadow: {cfg['shadow_primary']};
    transform: translateZ(48px) rotateX(4deg) rotateY(-4deg) rotateZ(5deg);
  }}
  .card-4 {{
    left: 348px;
    top: 122px;
    z-index: 4;
    background: {cfg['specimens'][3][2]};
    border-color: {cfg['front_border']};
    box-shadow: {cfg['shadow_front']};
    transform: translateZ(86px) rotateX(3deg) rotateY(-3deg) rotateZ(15.5deg);
  }}
</style>
</head>
<body>
  <div class="stage">
    <div class="bg-svg">{clean_svg}</div>
    <div class="deck">
      <div class="ambient-glow"></div>
      <div class="card card-1"><img src="{uris['c1']}" alt="雷达图示例"></div>
      <div class="card card-2"><img src="{uris['c2']}" alt="立体平面图示例"></div>
      <div class="card card-3"><img src="{uris['c3']}" alt="思维导图示例"></div>
      <div class="card card-4"><img src="{uris['c4']}" alt="爆炸图示例"></div>
    </div>
  </div>
</body>
</html>
"""


def optimize_png(path: Path) -> None:
    img = Image.open(path)
    img.save(path, format="PNG", optimize=True)


def render_all() -> None:
    with tempfile.TemporaryDirectory(prefix="ddcn-hero-") as tmp:
        tmp_dir = Path(tmp)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(device_scale_factor=2)
            for theme, cfg in CARDS.items():
                uris = {}
                copies = []
                for role, html_path, bg in cfg["specimens"]:
                    dst = tmp_dir / html_path.name
                    shutil.copy2(html_path, dst)
                    copies.append((role, dst, bg))
                subprocess.run(
                    [sys.executable, str(ROOT / "skills/diagram-design-cn/scripts/embed_fonts.py"), *(str(c[1]) for c in copies)],
                    check=True,
                    capture_output=True,
                )
                for role, dst, _bg in copies:
                    shot = tmp_dir / f"{theme}-{role}.png"
                    render_specimen(page, dst, shot)
                    uris[role] = to_data_uri(shot)
                svg_text = cfg["svg"].read_text(encoding="utf-8")
                comp_html = tmp_dir / f"hero-{theme}.html"
                comp_html.write_text(build_html(svg_text, uris, cfg), encoding="utf-8")
                subprocess.run(
                    [sys.executable, str(ROOT / "skills/diagram-design-cn/scripts/embed_fonts.py"), str(comp_html)],
                    check=True,
                    capture_output=True,
                )
                page.set_viewport_size({"width": 1200, "height": 440})
                page.goto(comp_html.resolve().as_uri(), wait_until="load")
                page.evaluate("() => document.fonts.ready")
                page.screenshot(path=str(cfg["out"]), omit_background=True)
                optimize_png(cfg["out"])
                kb = cfg["out"].stat().st_size / 1024
                print(f"OK {cfg['out'].relative_to(ROOT)} ({kb:.1f} KB)")
            browser.close()


if __name__ == "__main__":
    render_all()
