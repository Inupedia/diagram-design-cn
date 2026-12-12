"""仓库检查只读取项目文档，不扫描已忽略的依赖目录。"""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PUBLIC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PUBLIC / "tools"))
import check_project
import drift_report


class UpstreamLocalizationTests(unittest.TestCase):
    def test_new_skill_prompts_and_commands_require_localization(self):
        policy = json.loads((PUBLIC / "overlay/policy.json").read_text(encoding="utf-8"))
        for path in (
            "skills/diagram-design/prompts/redraw.md",
            "skills/diagram-design/commands/render.md",
        ):
            with self.subTest(path=path):
                action, manual = drift_report.classify(path, "新增", policy, {})
                self.assertTrue(manual)
                self.assertIn("需本地化", action)
        _, manual = drift_report.classify("skills/diagram-design/scripts/render.py", "新增", policy, {})
        self.assertFalse(manual)

    def test_drift_report_classifies_chinese_adaptation_domains(self):
        cases = {
            ("skills/diagram-design/SKILL.md", True): "design-protected",
            ("skills/diagram-design/references/style-guide.md", True): "design-protected",
            ("skills/diagram-design/assets/template.html", True): "design-protected",
            ("skills/diagram-design/references/type-architecture.md", True): "type-reference",
            ("skills/diagram-design/assets/example-flowchart.html", True): "example-asset",
            ("commands/diagram.md", True): "command-prompt",
            ("skills/diagram-design/scripts/self_check.py", True): "script-or-patch",
            ("skills/diagram-design/scripts/render.py", False): "auto-inherit",
        }
        for (path, manual), expected in cases.items():
            with self.subTest(path=path):
                self.assertEqual(drift_report.adaptation_domain(path, manual), expected)

    def test_chinese_design_contract_and_palette_invariants(self):
        contract = PUBLIC / "overlay/add/references/chinese-visual-design.md"
        self.assertTrue(contract.is_file())
        self.assertIn("chinese-visual-design.md", (PUBLIC / "overlay/replace/SKILL.md").read_text(encoding="utf-8"))
        self.assertIn("chinese-visual-design.md", (PUBLIC / ".agents/skills/sync-upstream/SKILL.md").read_text(encoding="utf-8"))
        default_style = json.loads((PUBLIC / "overlay/add/styles/default.json").read_text(encoding="utf-8"))
        self.assertEqual(default_style["typography"]["title"]["stack"], "sans")
        self.assertEqual(default_style["typography"]["title"]["weight"], 600)
        self.assertEqual(default_style["typography"]["arrow-label-text"]["tracking"], "0")
        sys.path.insert(0, str(PUBLIC / "overlay/add/scripts"))
        import reskin
        colors = default_style["colors"]
        bg_l = reskin.parse_color(colors["paper"])[1]
        bg_d = reskin.parse_color(colors["dark-bg"])[1]
        for role in ("ink", "muted", "soft", "accent", "link"):
            ratio = reskin.contrast(reskin.parse_color(colors[role])[1], bg_l)
            self.assertGreaterEqual(ratio, 4.5, f"浅色 {role} 对比度不足 4.5:1 ({ratio:.2f})")
        for role in ("paper-dark", "muted-dark", "soft-dark", "accent-dark", "link-dark"):
            ratio = reskin.contrast(reskin.parse_color(colors[role])[1], bg_d)
            self.assertGreaterEqual(ratio, 4.5, f"深色 {role} 对比度不足 4.5:1 ({ratio:.2f})")

    def test_eval_regression_suite_and_craft_heuristics(self):
        import eval_diagram
        suite = json.loads((PUBLIC / "evals/regression-prompts.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(suite["cases"]), 6)
        for case in suite["cases"]:
            self.assertTrue(case["prompt"] and case["must_include"] and case["visual_expectations"])
        # Verify stretched Chinese tracking, rotated Chinese axis titles, and non-mainland corner quotes are flagged
        bad_html = '<svg><text letter-spacing="0.3em">生产环境</text></svg>'
        errs, _ = eval_diagram.craft_checks(bad_html)
        self.assertTrue(any("中文大字距" in e for e in errs))
        rot_html = '<svg><text transform="rotate(-90 12 200)">每周活跃用户</text></svg>'
        errs_rot, _ = eval_diagram.craft_checks(rot_html)
        self.assertTrue(any("中文轴题被旋转" in e for e in errs_rot))
        quote_html = "<svg><text>\u300c订单已支付\u300d</text></svg>"
        errs_quote, _ = eval_diagram.craft_checks(quote_html)
        self.assertTrue(any("直角引号" in e for e in errs_quote))
        for slug in ("architecture", "flowchart", "layers", "bar", "high-level", "swimlane", "steps", "timeline", "sequence"):
            res = eval_diagram.evaluate_file(PUBLIC / f"skills/diagram-design-cn/assets/example-{slug}.html")
            self.assertTrue(res["passed"], f"example-{slug}.html failed eval: {res}")
            self.assertEqual(res["craft_notes"], [], f"example-{slug}.html has craft notes: {res['craft_notes']}")
        # 全画廊非皮肤/非终端页不得出现中文大字距或旧版衬线 H1
        for path in sorted((PUBLIC / "skills/diagram-design-cn/assets").glob("example-*.html")):
            if any(k in path.name for k in ("xinzhongshi", "zhongguohong", "terminal")):
                continue
            html = path.read_text(encoding="utf-8")
            errs, notes = eval_diagram.craft_checks(html)
            self.assertEqual(errs, [], f"{path.name} 存在中文审美错误：{errs}")
            self.assertFalse(
                any("--font-serif" in n for n in notes),
                f"{path.name} 仍使用旧版衬线 H1",
            )

    def test_eval_mobile_none_boundary_must_include_and_prompt_audit(self):
        import eval_diagram
        # 不含汉字时 minCjkScreenPx 为 None 不得触发 TypeError
        self.assertTrue(
            eval_diagram.evaluate_mobile_metrics(
                {"documentWidth": 360, "minCjkScreenPx": None, "clippedElements": []},
                has_cjk=False,
            )
        )
        self.assertFalse(
            eval_diagram.evaluate_mobile_metrics(
                {"documentWidth": 360, "minCjkScreenPx": None, "clippedElements": []},
                has_cjk=True,
            )
        )
        # must_include 保真校验
        case = {"must_include": ["边缘网关", "Redis", "Kafka"]}
        self.assertEqual(eval_diagram.check_must_include("<svg><text>边缘网关 Redis</text></svg>", case), ["Kafka"])
        self.assertEqual(eval_diagram.check_must_include("<svg><text>边缘网关 Redis Kafka</text></svg>", case), [])
        # 全仓提示词冲突审计 0 冲突
        self.assertEqual(eval_diagram.audit_prompts(PUBLIC), [])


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


    def test_readme_and_svg_metadata_match_the_catalog(self):
        self.write("README.md", "画廊收录 56 种图表类型。")
        hero = (
            '<svg xmlns="http://www.w3.org/2000/svg"><text id="type-count">56 种图表</text>'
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

        self.write("README.md", "画廊收录 54 种图表类型。")
        self.write("assets/readme/hero.svg", hero.replace("56 种图表", "54 种图表").replace("2.6.192-cn.1", "2.6.185-cn.2"))
        self.write("assets/readme/section-gallery.svg", gallery.replace("56 种", "54 种"))
        errors = check_project.check_readme_metadata(self.root, "2.6.192-cn.1", 56)
        self.assertEqual(
            errors,
            [
                "README 类型计数与资源清单不同步",
                "README 插图 hero.svg（type-count）应显示“56 种图表”",
                "README 插图 hero.svg（release-version）应显示“2.6.192-cn.1”",
                "README 插图 section-gallery.svg（desc）应显示“56 种图表类型的成品示例，可进入在线画廊切换浅色、深色与讲解档。”",
                "README 插图 section-gallery.svg（gallery-heading）应显示“成品画廊 · 56 种类型”",
            ],
        )


if __name__ == "__main__":
    unittest.main()
