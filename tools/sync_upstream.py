#!/usr/bin/env python3
"""把上游 diagram-design 的指定版本原样镜像到 upstream/，并刷新 UPSTREAM.lock.json。

    python3 tools/sync_upstream.py                    # 跟进上游 main
    python3 tools/sync_upstream.py --ref c2ca51d      # 固定到某个提交
    python3 tools/sync_upstream.py --source /path/to/clone   # 用本地克隆（离线 / 测试）
    python3 tools/sync_upstream.py --check            # 只校验 upstream/ 与 lock 一致

upstream/ 是只读镜像：任何手工改动都会被 --check 发现。中文化改动一律放在 overlay/。
退出码：0 = 已是最新或已更新；1 = 校验失败；3 = 有更新（配合 --dry-run）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIRROR = ROOT / "upstream"
LOCK = ROOT / "UPSTREAM.lock.json"
RELEASE = ROOT / "overlay/release.json"  # 上游版本变化时中文修订号归 1
DEFAULT_REPO = "https://github.com/cathrynlavery/diagram-design"

# 镜像范围：技能本体、仓库级校验脚本、决策记录、命令与许可。
INCLUDE = [
    "skills/diagram-design",
    "scripts",
    "docs/adr",
    "commands",
    "prompts",
    "action.yml",
    "LICENSE",
    "THIRD_PARTY_LICENSES.md",
    "CHANGELOG.md",
    ".codex-plugin/plugin.json",
]
# 图标原始素材只服务于上游的 icons.html 构建；成品 icons.html 已在 assets 中。
EXCLUDE = re.compile(r"^scripts/vendor/|/__pycache__/|\.pyc$|(^|/)\.DS_Store$")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


def tree_files(base: Path) -> list[str]:
    files: list[str] = []
    for entry in INCLUDE:
        path = base / entry
        if path.is_file():
            files.append(entry)
        elif path.is_dir():
            for sub in sorted(path.rglob("*")):
                rel = sub.relative_to(base).as_posix()
                if sub.is_file() and not EXCLUDE.search(rel):
                    files.append(rel)
    return sorted(files)


def manifest(base: Path) -> dict[str, str]:
    return {rel: sha256(base / rel) for rel in tree_files(base)}


def upstream_version(base: Path) -> str:
    data = json.loads((base / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    return str(data["version"])


def load_lock() -> dict:
    if LOCK.exists():
        return json.loads(LOCK.read_text(encoding="utf-8"))
    return {}


def checkout(repo: str, ref: str, workdir: Path) -> Path:
    target = workdir / "upstream"
    subprocess.run(
        ["git", "clone", "--quiet", "--filter=blob:none", repo, str(target)],
        check=True,
    )
    git("checkout", "--quiet", ref, cwd=target)
    return target


def check() -> int:
    lock = load_lock()
    if not lock:
        print("FAIL 缺少 UPSTREAM.lock.json")
        return 1
    actual = manifest(MIRROR)
    expected = lock.get("files", {})
    problems = []
    for rel in sorted(set(actual) | set(expected)):
        if rel not in actual:
            problems.append(f"缺失 {rel}")
        elif rel not in expected:
            problems.append(f"多出 {rel}（upstream/ 只能由同步工具写入）")
        elif actual[rel] != expected[rel]:
            problems.append(f"被改动 {rel}（中文化改动请放到 overlay/）")
    if problems:
        print("FAIL upstream/ 与 UPSTREAM.lock.json 不一致：")
        for line in problems[:50]:
            print(f"  - {line}")
        return 1
    print(f"OK upstream/ = {lock['version']} ({lock['commit'][:7]})，{len(actual)} 个文件")
    return 0


def sync(source: Path, repo: str, dry_run: bool) -> int:
    commit = git("rev-parse", "HEAD", cwd=source)
    date = git("log", "-1", "--format=%cI", cwd=source)
    version = upstream_version(source)
    files = manifest(source)
    old = load_lock()
    if old.get("commit") == commit and old.get("files") == files:
        print(f"已是最新：{version} ({commit[:7]})")
        return 0
    if dry_run:
        print(f"有更新：{old.get('version', '无')} -> {version} ({commit[:7]})")
        return 3
    if MIRROR.exists():
        shutil.rmtree(MIRROR)
    for rel in files:
        dest = MIRROR / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / rel, dest)
    lock = {
        "repository": repo,
        "commit": commit,
        "version": version,
        "committed_at": date,
        "previous_commit": old.get("commit"),
        "previous_version": old.get("version"),
        "files": files,
    }
    LOCK.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if old.get("version") != version:
        RELEASE.write_text(json.dumps({"cn_revision": 1}) + "\n", encoding="utf-8")
    print(f"已同步：{old.get('version', '无')} -> {version} ({commit[:7]})，{len(files)} 个文件")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", default=DEFAULT_REPO)
    parser.add_argument("--ref", default="main")
    parser.add_argument("--source", type=Path, help="已检出的上游目录，跳过 clone")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.check:
        return check()
    if args.source:
        return sync(args.source.resolve(), args.repo, args.dry_run)
    with tempfile.TemporaryDirectory() as tmp:
        return sync(checkout(args.repo, args.ref, Path(tmp)), args.repo, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
