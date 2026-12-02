#!/usr/bin/env python3
"""为 diagram-design-cn 分阶段同步上游，输出简短的本地化清单与验收结果。"""

from __future__ import annotations

import argparse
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


def review(base_ref: str) -> None:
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
        print(f"  {item['status']} {item['path']} · {item['action']}")
    listed = {item["path"] for item in manual}
    for problem in data["build_problems"]:
        kind, _, relative = problem.partition("：")
        path = drift_report.SKILL_PREFIX + relative
        if kind in {"未本地化", "译文待复核"} and path in listed:
            continue
        print(f"  {problem}")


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
            (r"(?<=/badge/version-)[\d.]+--cn\.\d+(?=-)", version.replace("-", "--")),
            (r'(?<=alt="version )[\d.]+-cn\.\d+(?=")', version),
            (r"(?<=/badge/types-)\d+(?=-)", count),
            (r'(?<=alt=")\d+(?= diagram types")', count),
            (r"\d+(?=(?:\*\*)?\s+种(?:图表)?类型)", count),
            (r"(?<=完整 )\d+(?= 张)", count),
        ],
        "assets/readme/hero.svg": [
            (r'(<text id="type-count"[^>]*>)\d+( types</text>)', rf"\g<1>{count}\g<2>"),
            (r'(<text id="release-version"[^>]*>)[^<]+(</text>)', rf"\g<1>{version}\g<2>"),
        ],
        "assets/readme/section-gallery.svg": [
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
            if not matches:
                raise ValueError(f"{relative} 缺少版本或类型数标记：{pattern}")
        after = text.encode(encoding)
        if after != before:
            rendered[path] = after
    for path, data in rendered.items():
        path.write_bytes(data)
    print(f"OK README 与插图 · {version} · {count} 种类型 · 更新 {len(rendered)} 个文件", flush=True)


def verify() -> None:
    run("tools/sync_upstream.py", "--check")
    run("tools/gen_metrics.py", "--check")
    run("tools/build_skill.py", "--check", "--strict")
    run("tools/build_gallery.py", "--check")
    run("tools/check_project.py", "--skip-family")
    run("-m", "pytest", "tests", "-q")
    run("tools/run_upstream_verifiers.py")
    run("tools/e2e_render.py", "--offline")


def finish() -> None:
    run("tools/build_skill.py", "--strict")
    gallery = build_skill.REPLACE / "assets/index.html"
    before = gallery.read_bytes()
    run("tools/build_gallery.py")
    if gallery.read_bytes() != before:
        run("tools/build_skill.py", "--strict")
    sync_readme()
    run("tools/screenshots.py")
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
    actions.add_parser("finish", help="重建中文产物、更新 README 和截图并验收")
    actions.add_parser("verify", help="只运行验收")
    args = parser.parse_args()

    if args.action == "prepare":
        if args.source:
            prepare(args.source.resolve())
        else:
            with tempfile.TemporaryDirectory(prefix="ddcn-upstream-") as tmp:
                prepare(sync_upstream.checkout(sync_upstream.DEFAULT_REPO, args.ref, Path(tmp)))
    elif args.action == "review":
        review(args.base_ref)
    elif args.action == "finish":
        finish()
    else:
        verify()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
