#!/usr/bin/env python3
"""将 SVG 排版骨架与真实渲染图表合成为浅色/深色双版 Hybrid README Hero PNG。"""

from __future__ import annotations

import base64
import re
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
        "border": "rgba(20, 23, 31, 0.12)",
        "primary_border": "rgba(79, 70, 229, 0.28)",
        "shadow": "0 14px 36px rgba(15, 23, 42, 0.12), 0 2px 8px rgba(15, 23, 42, 0.06)",
        "primary_shadow": "0 22px 48px rgba(15, 23, 42, 0.16), 0 4px 12px rgba(79, 70, 229, 0.10)",
        "specimens": [
            ("back", ASSETS_DIR / "example-axonometric-plan.html", "#ffffff"),
            ("primary", ASSETS_DIR / "example-architecture-modular.html", "#ffffff"),
            ("accent", ASSETS_DIR / "example-exploded.html", "#ffffff"),
        ],
    },
    "dark": {
        "svg": README_DIR / "source/hero-dark.svg",
        "out": README_DIR / "hero-dark.png",
        "border": "rgba(236, 238, 244, 0.14)",
        "primary_border": "rgba(129, 140, 248, 0.40)",
        "shadow": "0 16px 40px rgba(0, 0, 0, 0.48), 0 2px 10px rgba(0, 0, 0, 0.30)",
        "primary_shadow": "0 24px 56px rgba(0, 0, 0, 0.62), 0 4px 16px rgba(129, 140, 248, 0.14)",
        "specimens": [
            ("back", ASSETS_DIR / "example-axonometric-plan-dark.html", "#0c0e14"),
            ("primary", ASSETS_DIR / "example-architecture-modular-dark.html", "#0c0e14"),
            ("accent", ASSETS_DIR / "example-exploded-dark.html", "#0c0e14"),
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
  .card {{
    position: absolute;
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid {cfg['border']};
    box-shadow: {cfg['shadow']};
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 8px;
  }}
  .card img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    object-position: center center;
    display: block;
  }}
  .card-back {{
    left: 790px;
    top: 20px;
    width: 380px;
    height: 214px;
    z-index: 1;
    background: {cfg['specimens'][0][2]};
  }}
  .card-primary {{
    left: 548px;
    top: 86px;
    width: 428px;
    height: 250px;
    z-index: 2;
    border: 1.5px solid {cfg['primary_border']};
    box-shadow: {cfg['primary_shadow']};
    background: {cfg['specimens'][1][2]};
  }}
  .card-accent {{
    left: 856px;
    top: 232px;
    width: 314px;
    height: 184px;
    z-index: 3;
    border: 1px solid {cfg['border']};
    box-shadow: {cfg['primary_shadow']};
    background: {cfg['specimens'][2][2]};
  }}
</style>
</head>
<body>
  <div class="stage">
    <div class="bg-svg">{clean_svg}</div>
    <div class="card card-back"><img src="{uris['back']}" alt="分层架构图示例"></div>
    <div class="card card-accent"><img src="{uris['accent']}" alt="信息图示例"></div>
    <div class="card card-primary"><img src="{uris['primary']}" alt="模块化架构图示例"></div>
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
                for role, html_path, _bg in cfg["specimens"]:
                    shot = tmp_dir / f"{theme}-{role}.png"
                    render_specimen(page, html_path, shot)
                    uris[role] = to_data_uri(shot)
                svg_text = cfg["svg"].read_text(encoding="utf-8")
                comp_html = tmp_dir / f"hero-{theme}.html"
                comp_html.write_text(build_html(svg_text, uris, cfg), encoding="utf-8")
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
