"""只复制技能目录后仍可执行用户工作流，不依赖仓库工具或测试。"""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET

PUBLIC = Path(__file__).resolve().parents[1]
SOURCE = PUBLIC / "skills/diagram-design-cn"


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name).resolve()
        cls.skill = cls.base / "skill"
        shutil.copytree(SOURCE, cls.skill, ignore=shutil.ignore_patterns("__pycache__"))
        cls.work = cls.base / "output"
        cls.work.mkdir()

    def cli(self, script, *args):
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        run = subprocess.run(
            [sys.executable, str(self.skill / "scripts" / script), *map(str, args)],
            cwd=self.work,
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        return run.stdout

    def test_document_resources_are_contained_in_skill(self):
        for path in self.skill.rglob("*.md"):
            for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", path.read_text()):
                local = target.split("#")[0]
                if not local or re.match(r"[a-z][a-z0-9+.-]*:", local):
                    continue
                resource = (path.parent / local).resolve()
                with self.subTest(document=path.relative_to(self.skill), target=local):
                    self.assertTrue(resource.is_relative_to(self.skill))
                    self.assertTrue(resource.exists())

    def test_installed_feedback_workflow_is_draft_only(self):
        self.assertFalse((self.skill / "scripts/report_issue.py").exists())
        guide = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("report_issue.py", guide)

    def test_package_avoids_third_party_content_exposure_triggers(self):
        guide = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("全程离线本地运行", guide)
        self.assertIn("可选分支：重绘工作区自有图表源码", guide)
        forbidden = (
            "agent-browser",
            "抓取在线网站",
            "抓取页面",
            "这是一个外部网址",
            "excalidraw.com",
            "源是别家的品牌图",
            "引用 [README 安装指引](https://",
        )
        docs = [self.skill / "SKILL.md", *sorted((self.skill / "references").glob("*.md"))]
        for path in docs:
            text = path.read_text(encoding="utf-8")
            for phrase in forbidden:
                with self.subTest(document=path.relative_to(self.skill), phrase=phrase):
                    self.assertNotIn(phrase, text)

    def test_detached_user_workflow_keeps_package_unchanged(self):
        before = {
            p.relative_to(self.skill): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in self.skill.rglob("*")
            if p.is_file()
        }
        source = self.skill / "assets/example-architecture.html"
        self.cli("check.py", source)
        renamed = self.work / "diagram.html"
        self.cli("reskin.py", "--skin", "default", source, "-o", renamed)
        self.cli("check.py", renamed)
        exported = self.work / "diagram.svg"
        self.cli("export.py", renamed, "--format", "svg", "-o", exported)
        self.assertEqual(ET.parse(exported).getroot().attrib["viewBox"], "0 0 1000 360")
        config = self.cli(
            "profiles.py",
            "resolve",
            "--project",
            self.work,
            "--library",
            self.work / "profiles",
        ).strip()
        self.assertEqual(Path(config), self.skill / "styles/default.json")
        routes = json.loads(self.cli("catalog.py", "蜂群"))
        self.assertEqual(routes[0]["id"], "scatter")
        for script in (
            "embed_fonts.py",
            "content_check.py",
            "reading_check.py",
            "drawio_extract.py",
            "mermaid_extract.py",
            "export.py",
        ):
            with self.subTest(script=script):
                self.cli(script, "--help")
        after = {
            p.relative_to(self.skill): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in self.skill.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts
        }
        self.assertEqual(after, before)

    def test_gallery_workflow_exports_independent_chinese_svg_namespaces(self):
        source = self.skill / "assets/example-flowchart.html"
        svg_namespace = "{http://www.w3.org/2000/svg}"
        marker_sets = []
        for name in ("线上告警处置", "轮值告警分流"):
            with self.subTest(name=name):
                html = self.work / f"{name}.html"
                self.cli("reskin.py", "--skin", "default", source, "-o", html)
                self.cli("export.py", html, "--format", "svg")
                svg = html.with_suffix(".svg").read_text(encoding="utf-8")
                root = ET.fromstring(svg)
                root_id = f"u-{name.encode('utf-8').hex()}--root"
                self.assertEqual(root.attrib["id"], root_id)
                self.assertIn(f"#{root_id}", svg)
                self.assertEqual(root.attrib["aria-labelledby"], f"{name}-title {name}-desc")
                markers = {node.attrib["id"] for node in root.iter(svg_namespace + "marker")}
                references = {node.attrib["marker-end"] for node in root.iter() if "marker-end" in node.attrib}
                self.assertTrue(markers)
                self.assertEqual(references, {f"url(#{marker})" for marker in markers})
                self.assertIn("data:font/woff2;base64,", svg)
                self.assertNotIn("@import", svg)
                marker_sets.append(markers)
        self.assertEqual(len(marker_sets), 2)
        self.assertTrue(marker_sets[0].isdisjoint(marker_sets[1]))

    def test_builtin_presets_are_read_only_until_loaded_and_library_copy_wins(self):
        project = self.work / "preset-project"
        project.mkdir()
        library = self.work / "preset-library"
        options = ("--project", project, "--library", library)
        listing = self.cli("profiles.py", "list", *options)
        self.assertFalse(library.exists())
        for slug in ("blueprint", "mono-print", "graphite"):
            self.assertIn(f"{slug}（内置预设", listing)
            self.cli("profiles.py", "load", slug, *options)
            self.assertEqual(Path(self.cli("profiles.py", "resolve", *options).strip()), library / f"{slug}.json")
            active = json.loads(self.cli("profiles.py", "show", *options))
            self.assertIn("Noto Sans SC", active["fonts"]["sans"])
            self.assertEqual(active["colors"]["paper-2-dark"], active["colors"]["dark-bg"])

        custom = library / "blueprint.json"
        data = json.loads(custom.read_text(encoding="utf-8"))
        data["name"] = "我的蓝图"
        custom.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        self.cli("profiles.py", "switch", "blueprint", *options)
        self.assertEqual(json.loads(self.cli("profiles.py", "show", *options))["name"], "我的蓝图")
        self.cli("profiles.py", "reset", *options)
        self.cli("profiles.py", "delete", "blueprint", *options)
        self.assertIn("blueprint（内置预设", self.cli("profiles.py", "list", *options))

    def test_package_passes_hermes_install_scan(self):
        script = PUBLIC / "upstream/scripts/test-install-scan.py"
        spec = importlib.util.spec_from_file_location("upstream_test_install_scan", script)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name, rule, must_flag, must_pass, _ in module.RULES:
            for sample in must_flag:
                self.assertIsNotNone(rule.search(sample), f"{name} missed {sample!r}")
            for sample in must_pass:
                self.assertIsNone(rule.search(sample), f"{name} falsely flagged {sample!r}")
        module.ROOT = self.base
        scanned, matches = module.scan(self.skill)
        self.assertGreater(scanned, 0)
        for name, _, _, _, hint in module.RULES:
            self.assertEqual(matches[name], [], f"Hermes {name} matched Chinese skill: {matches[name]} ({hint})")

    @unittest.skipUnless(
        importlib.util.find_spec("playwright") and importlib.util.find_spec("fontTools"),
        "browser + font dependencies required",
    )
    def test_detached_font_embedding_reading_and_png_export(self):
        source = self.skill / "assets/example-architecture.html"
        output = self.work / "arch-copy.html"
        self.cli("reskin.py", "--skin", "default", source, "-o", output)
        self.cli("embed_fonts.py", output, "--strip")
        self.assertNotIn("/*fonts:begin", output.read_text())
        self.cli("embed_fonts.py", output)
        self.assertIn("data:font/woff2;base64,", output.read_text())
        reading = self.work / "arch-reading.html"
        result = json.loads(self.cli("reading_check.py", output, "-o", reading))
        self.assertEqual(result["after"]["clippedElements"], [])
        self.assertGreaterEqual(result["after"]["minCjkScreenPx"], 9.99)
        png = self.work / "arch.png"
        self.cli("export.py", reading, "--format", "png", "--scale", "1", "-o", png)
        data = png.read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", data[16:24])
        self.assertAlmostEqual(width, 1000, delta=1)
        self.assertAlmostEqual(height, 360, delta=1)


if __name__ == "__main__":
    unittest.main()
