#!/usr/bin/env python3
"""为 diagram-design-cn 分阶段同步上游，输出简短的本地化清单与验收结果。"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import build_skill
import drift_report
import sync_upstream

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
FLAGSHIP_EXAMPLES = [
    "skills/diagram-design-cn/assets/example-architecture.html",
    "skills/diagram-design-cn/assets/example-flowchart.html",
    "skills/diagram-design-cn/assets/example-layers.html",
    "skills/diagram-design-cn/assets/example-bar.html",
    "skills/diagram-design-cn/assets/example-high-level.html",
    "skills/diagram-design-cn/assets/example-swimlane.html",
    "skills/diagram-design-cn/assets/example-steps.html",
    "skills/diagram-design-cn/assets/example-timeline.html",
    "skills/diagram-design-cn/assets/example-sequence.html",
]


def run(*args: str) -> None:
    print(f"→ {' '.join(args)}", flush=True)
    proc = subprocess.run(
        [sys.executable, *args], cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    lines = proc.stdout.splitlines()
    if proc.returncode:
        failures = [line for line in lines if "FAIL" in line or "失败" in line]
        print("\n".join(failures[-12:] if failures else lines[-16:]))
        raise SystemExit(proc.returncode)
    summary = lines[-1] if lines else "通过"
    print(f"  {summary}", flush=True)


def review(base_ref: str, init_record: Path | None = None) -> None:
    data = drift_report.report(base_ref)
    before, after = data["from"], data["to"]
    if not before["commit"]:
        raise ValueError(f"基准 {base_ref} 缺少上游锁定记录")
    manual = [item for item in data["changes"] if item["manual"]]
    print(
        f"{before['version']} → {after['version']} ({after['commit'][:7]})"
        f" · {len(data['changes'])} 个上游文件变更，{len(manual)} 个待复核"
    )
    for item in manual:
        domain = item.get("domain", "")
        tag = f"[{domain}] " if domain else ""
        print(f"  {tag}{item['status']} {item['path']} · {item['action']}")
    listed = {item["path"] for item in manual}
    for problem in data["build_problems"]:
        kind, _, relative = problem.partition("：")
        path = drift_report.SKILL_PREFIX + relative
        if kind in {"未本地化", "译文待复核"} and path in listed:
            continue
        print(f"  {problem}")
    if init_record is not None:
        record = {
            "schema": 1,
            "from": before,
            "to": after,
            "items": [
                {
                    "domain": item.get("domain", "unknown"),
                    "file": item["path"],
                    "status": item["status"],
                    "inherited": [],
                    "adapted": [],
                    "preserved": [],
                    "conflicts_resolved": [],
                }
                for item in manual
            ],
        }
        init_record.parent.mkdir(parents=True, exist_ok=True)
        init_record.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"OK 已生成语义合并记录模板：{init_record}")


def verify_record(record_path: Path) -> None:
    """核验同步语义合并记录：每项人工文件均需交代继承/适配/保护结论，且构建报告无残留待复核项。"""
    data = json.loads(record_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    for item in data.get("items", []):
        file_rel = item.get("file", "<unknown>")
        if not any(item.get(k) for k in ("inherited", "adapted", "preserved")):
            errors.append(f"{file_rel} 缺少语义合并结论（inherited / adapted / preserved 至少填一项）")
    report = build_skill.read_json(build_skill.REPORT, {})
    for problem in build_skill.problems(report):
        errors.append(f"构建门禁未清零：{problem}")
    if errors:
        for err in errors:
            print(f"FAIL {err}")
        raise SystemExit(1)
    print(f"OK 语义合并记录验证通过：{len(data.get('items', []))} 项已记录且构建门禁清零")


def prepare(source: Path) -> None:
    before = sync_upstream.load_lock()
    after = sync_upstream.git("rev-parse", "HEAD", cwd=source)
    if sync_upstream.check():
        raise SystemExit(1)
    if before["commit"] == after:
        print(f"已是最新：{before['version']} ({after[:7]})")
        return
    sync_upstream.sync(source, sync_upstream.DEFAULT_REPO, dry_run=False)
    run("tools/build_skill.py")
    review("HEAD")


def sync_readme() -> None:
    version = build_skill.version()
    catalog = build_skill.read_json(build_skill.OUT / "references/catalog.json", {})
    count = str(len(catalog["types"]))
    updates = {
        "README.md": [
            (r"(?<=画廊收录 )\d+(?= 种图表类型)", count),
        ],
        "assets/readme/hero.svg": [
            (r'(<text id="type-count"[^>]*>)\d+( types</text>)', rf"\g<1>{count}\g<2>"),
            (r'(<text id="release-version"[^>]*>)[^<]+(</text>)', rf"\g<1>{version}\g<2>"),
        ],
        "assets/readme/source/hero-dark.svg": [
            (r'(<text id="type-count"[^>]*>)\d+( types</text>)', rf"\g<1>{count}\g<2>"),
            (r'(<text id="release-version"[^>]*>)[^<]+(</text>)', rf"\g<1>{version}\g<2>"),
        ],
        "assets/readme/section-gallery.svg": [
            (r'(?<=<desc id="desc">)\d+(?= 种图表类型)', count),
            (r'(<text id="gallery-heading"[^>]*>成品画廊 · )\d+( 种类型</text>)', rf"\g<1>{count}\g<2>"),
        ],
        "assets/readme/section-gallery-dark.svg": [
            (r'(?<=<desc id="desc">)\d+(?= 种图表类型)', count),
            (r'(<text id="gallery-heading"[^>]*>成品画廊 · )\d+( 种类型</text>)', rf"\g<1>{count}\g<2>"),
        ],
    }
    rendered = {}
    for relative, substitutions in updates.items():
        path = ROOT / relative
        before = path.read_bytes()
        encoding = "utf-8-sig" if before.startswith(b"\xef\xbb\xbf") else "utf-8"
        text = before.decode(encoding)
        for pattern, value in substitutions:
            text, matches = re.subn(pattern, value, text)
            if matches != 1:
                raise ValueError(f"{relative} 应有且仅有一处版本或类型数标记：{pattern}")
        after = text.encode(encoding)
        if after != before:
            rendered[path] = after
    for path, data in rendered.items():
        path.write_bytes(data)
    if any(p.name in ("hero.svg", "hero-dark.svg") for p in rendered) or not (ROOT / "assets/readme/hero-light.png").exists():
        run("tools/render_readme_hero.py")
    print(f"OK README 与插图 · {version} · {count} 种类型 · 更新 {len(rendered)} 个文件", flush=True)


def verify() -> None:
    run("tools/sync_upstream.py", "--check")
    run("tools/gen_metrics.py", "--check")
    run("tools/build_skill.py", "--check", "--strict")
    run("tools/build_gallery.py", "--check")
    run("tools/check_project.py", "--skip-family")
    run("tools/eval_diagram.py", "--audit-prompts", *FLAGSHIP_EXAMPLES)
    run("-m", "pytest", "tests", "-q")
    run("tools/run_upstream_verifiers.py")
    run("tools/e2e_render.py", "--offline")


def finish(screenshots_only: list[str] | None = None) -> None:
    run("tools/build_skill.py", "--strict")
    gallery = build_skill.REPLACE / "assets/index.html"
    before = gallery.read_bytes()
    run("tools/build_gallery.py")
    if gallery.read_bytes() != before:
        run("tools/build_skill.py", "--strict")
    sync_readme()
    screenshot_args = ("--only", *screenshots_only) if screenshots_only else ()
    run("tools/screenshots.py", *screenshot_args)
    verify()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    start = actions.add_parser("prepare", help="同步镜像并列出需要本地化的文件")
    ref = start.add_mutually_exclusive_group()
    ref.add_argument("--ref", default="main", help="上游分支、标签或提交（默认 main）")
    ref.add_argument("--source", type=Path, help="已经检出的上游目录，用于离线同步")
    pending = actions.add_parser("review", help="列出需要本地化的文件")
    pending.add_argument("--base-ref", default="HEAD", help="同步前的本地基准提交")
    pending.add_argument("--init-record", type=Path, help="写出可追溯语义合并记录模板 JSON")
    check_rec = actions.add_parser("verify-record", help="校验语义合并记录与构建门禁一致")
    check_rec.add_argument("record", type=Path, help="语义合并记录 JSON 路径")
    build = actions.add_parser("finish", help="重建中文产物、更新 README 和截图并验收")
    build.add_argument("--screenshots-only", nargs="+", metavar="卡片ID", help="按本次画廊影响范围更新指定缩略图")
    actions.add_parser("verify", help="只运行验收")
    args = parser.parse_args()

    if args.action == "prepare":
        if args.source:
            prepare(args.source.resolve())
        else:
            with tempfile.TemporaryDirectory(prefix="ddcn-upstream-") as tmp:
                prepare(sync_upstream.checkout(sync_upstream.DEFAULT_REPO, args.ref, Path(tmp)))
    elif args.action == "review":
        review(args.base_ref, init_record=args.init_record)
    elif args.action == "verify-record":
        verify_record(args.record)
    elif args.action == "finish":
        finish(args.screenshots_only)
    else:
        verify()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
