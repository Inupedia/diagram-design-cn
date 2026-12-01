"""导出入口与上游导出器的契约测试。"""

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "skills/diagram-design-cn"
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import export as diagram_export  # noqa: E402
import export_svg  # noqa: E402
from html_tools import select_svg  # noqa: E402


def browser_path():
    configured = os.environ.get("DDZH_BROWSER_EXECUTABLE") or os.environ.get("DD_BROWSER_EXECUTABLE")
    if configured:
        return configured
    chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if chrome.exists():
        return str(chrome)
    if importlib.util.find_spec("playwright"):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            executable = p.chromium.executable_path
            if Path(executable).is_file():
                return executable
    return None


BROWSER = browser_path()


class SvgExportTests(unittest.TestCase):
    def test_nested_icon_is_preserved_with_main_diagram(self):
        svg = (
            '<svg role="img" viewBox="0 0 1000 360"><title id="keep">图</title>'
            '<svg viewBox="0 0 24 24"><path d="M0 0"/></svg><text>后续节点</text></svg>'
        )
        selected = select_svg("<html><body>" + svg + "</body></html>").source
        self.assertEqual(selected, svg)
        document = ET.fromstring(
            export_svg.export_svg_document(
                "<html><body>" + svg + "</body></html>", Path("keep.html"), system_fonts=True
            )
        )
        self.assertTrue(any(e.text == "后续节点" for e in document.iter()))

    def test_real_svg_export_preserves_title_ids_and_main_geometry(self):
        source = ROOT / "assets/example-architecture.html"
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "out.svg"
            diagram_export.export(source, "svg", target, system_fonts=True)
            tree = ET.fromstring(target.read_text())
        self.assertEqual(tree.attrib["viewBox"], "0 0 1000 360")
        self.assertEqual(tree[0].attrib["id"], "example-architecture-title")
        self.assertEqual(
            tree.attrib["aria-labelledby"],
            "example-architecture-title example-architecture-desc",
        )


@unittest.skipUnless(
    importlib.util.find_spec("playwright") and BROWSER,
    "Playwright + Chrome/Chromium required",
)
class PngExportTests(unittest.TestCase):
    def test_real_pixel_dimensions_fractional_scale_and_source_unchanged(self):
        from PIL import Image

        source = ROOT / "assets/example-architecture.html"
        original = source.read_bytes()
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "diagram.png"
            diagram_export.export(source, "png", target, scale=1.25)
            with Image.open(target) as image:
                self.assertAlmostEqual(image.size[0], 1250, delta=1)
                self.assertAlmostEqual(image.size[1], 450, delta=1)
        self.assertEqual(source.read_bytes(), original)

    def test_motion_exports_stable_complete_frame(self):
        from PIL import Image

        source = ROOT / "assets/example-policy-trace-animated.html"
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "motion.png"
            diagram_export.export(source, "png", target, scale=1)
            size = diagram_export.svg_dimensions(select_svg(source.read_text()).source)
            with Image.open(target) as image:
                self.assertAlmostEqual(image.size[0], int(size[0]), delta=1)
                self.assertAlmostEqual(image.size[1], int(size[1]), delta=1)


if __name__ == "__main__":
    unittest.main()
