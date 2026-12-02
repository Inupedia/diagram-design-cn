"""仓库检查只读取项目文档，不扫描已忽略的依赖目录。"""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PUBLIC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PUBLIC / "tools"))
import check_project


class ProjectDocumentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.write(".gitignore", ".venv-test/\nvendor/\n")

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.root), *args],
            check=True,
            capture_output=True,
            text=True,
        )

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_ci_dependencies_and_git_metadata_do_not_become_project_docs(self):
        self.write("README.md", "[guide](docs/guide.md)")
        self.write("docs/guide.md", "[readme](../README.md)")
        self.git("add", "README.md")
        self.write(
            ".venv-test/lib/python3.12/site-packages/playwright/driver/package/lib/tools/skills/playwright-cli/SKILL.md",
            "[recording](.playwright-cli/page-2026-02-14T19-22-42-679Z.yml)",
        )
        self.write("vendor/another-package/README.md", "[missing](missing.md)")
        self.write(".git/cache/README.md", "[missing](missing.md)")
        self.assertEqual(check_project.check_document_links(self.root), [])

    def test_tracked_and_new_project_documents_still_reject_broken_links(self):
        self.write("README.md", "[missing](missing.md)")
        self.git("add", "README.md")
        self.write("docs/new.md", "[missing](also-missing.md)")
        # Ignore rules must not hide a document already owned by the repository.
        self.write(".gitignore", ".venv-test/\nvendor/\nREADME.md\n")
        errors = check_project.check_document_links(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any(error.startswith("README.md ") for error in errors))
        self.assertTrue(any(error.startswith("docs/new.md ") for error in errors))
        self.write("missing.md", "present")
        self.write("docs/also-missing.md", "present")
        self.assertEqual(check_project.check_document_links(self.root), [])


    def test_readme_svg_metadata_cannot_lag_behind_the_badges(self):
        self.write(
            "README.md",
            '<img src="https://img.shields.io/badge/version-2.6.192--cn.1-1c2436.svg" '
            'alt="version 2.6.192-cn.1"><img src="https://img.shields.io/badge/types-56-0f766e.svg">',
        )
        hero = (
            '<svg xmlns="http://www.w3.org/2000/svg"><text id="type-count">56 types</text>'
            '<text id="release-version">2.6.192-cn.1</text></svg>'
        )
        gallery = (
            '<svg xmlns="http://www.w3.org/2000/svg">'
            '<desc id="desc">56 种图表类型的成品示例，可进入在线画廊切换浅色、深色与讲解档。</desc>'
            '<text id="gallery-heading">成品画廊 · 56 种类型</text></svg>'
        )
        self.write("assets/readme/hero.svg", hero)
        self.write("assets/readme/section-gallery.svg", gallery)
        self.assertEqual(check_project.check_readme_metadata(self.root, "2.6.192-cn.1", 56), [])

        self.write("assets/readme/hero.svg", hero.replace("56 types", "54 types").replace("2.6.192-cn.1", "2.6.185-cn.2"))
        self.write("assets/readme/section-gallery.svg", gallery.replace("56 种", "54 种"))
        errors = check_project.check_readme_metadata(self.root, "2.6.192-cn.1", 56)
        self.assertEqual(
            errors,
            [
                "README 插图 hero.svg（type-count）应显示「56 types」",
                "README 插图 hero.svg（release-version）应显示「2.6.192-cn.1」",
                "README 插图 section-gallery.svg（desc）应显示「56 种图表类型的成品示例，可进入在线画廊切换浅色、深色与讲解档。」",
                "README 插图 section-gallery.svg（gallery-heading）应显示「成品画廊 · 56 种类型」",
            ],
        )


if __name__ == "__main__":
    unittest.main()
