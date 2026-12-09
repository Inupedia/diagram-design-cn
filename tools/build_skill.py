#!/usr/bin/env python3
"""由 upstream/ 镜像与 overlay/ 中文覆盖层，确定性地构建 skills/diagram-design-cn/。

    python3 tools/build_skill.py            # 构建并写出 build-report.json
    python3 tools/build_skill.py --check    # 不写盘，校验已提交的产物可被精确复现
    python3 tools/build_skill.py --strict   # 存在未本地化、过期翻译或补丁失败即退出 1
    python3 tools/build_skill.py --relock PATH...  # 确认这些覆盖文件已按当前上游复核

构建顺序（后者覆盖前者）：
  1. 上游技能目录原样透传（overlay/drop.json 列出的除外）
  2. overlay/patches/*.patch 按文件名顺序应用到透传文件
  3. overlay/replace/ 整体替换上游同路径文件（须有上游对应文件）
  4. overlay/add/ 加入中文版独有文件（上游不得有同路径文件）
  5. 生成插件清单与版本号
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_SKILL = ROOT / "upstream" / "skills" / "diagram-design"
OVERLAY = ROOT / "overlay"
REPLACE = OVERLAY / "replace"
ADD = OVERLAY / "add"
PATCHES = OVERLAY / "patches"
DROP = OVERLAY / "drop.json"
POLICY = OVERLAY / "policy.json"
RELEASE = OVERLAY / "release.json"
LOC_LOCK = OVERLAY / "localization.lock.json"
UPSTREAM_LOCK = ROOT / "UPSTREAM.lock.json"
OUT = ROOT / "skills" / "diagram-design-cn"
REPORT = ROOT / "build-report.json"
MANIFEST_TEMPLATE = OVERLAY / "plugin.json"
STRINGS = OVERLAY / "strings"
MANIFEST_TARGETS = [".codex-plugin/plugin.json", ".claude-plugin/plugin.json"]
IGNORED = {".DS_Store"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files_under(base: Path) -> list[str]:
    if not base.exists():
        return []
    return sorted(
        p.relative_to(base).as_posix()
        for p in base.rglob("*")
        if p.is_file() and p.name not in IGNORED and "__pycache__" not in p.parts
    )


def read_json(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def version() -> str:
    upstream = read_json(UPSTREAM_LOCK, {}).get("version", "0.0.0")
    release = read_json(RELEASE, {"cn_revision": 1})
    return f"{upstream}-cn.{release['cn_revision']}"


def patch_targets(patch: Path) -> list[str]:
    return [
        line[len("+++ b/"):].strip()
        for line in patch.read_text(encoding="utf-8").splitlines()
        if line.startswith("+++ b/")
    ]


def apply_patches(out: Path) -> list[dict]:
    """out 必须在任何 git 仓库之外：仓库内的 git apply 会按仓库根解析路径并静默跳过。"""
    results = []
    for patch in sorted(PATCHES.glob("*.patch")):
        targets = patch_targets(patch)
        before = {t: sha256(out / t) if (out / t).exists() else None for t in targets}
        proc = subprocess.run(
            ["git", "apply", "--whitespace=nowarn", "-p1", str(patch)],
            cwd=out, capture_output=True, text=True,
            env={**os.environ, "GIT_CEILING_DIRECTORIES": str(out.parent)},
        )
        entry = {"patch": patch.name, "targets": targets, "ok": proc.returncode == 0}
        if proc.returncode != 0:
            entry["error"] = proc.stderr.strip()
        elif any(before[t] == (sha256(out / t) if (out / t).exists() else None) for t in targets):
            entry["ok"] = False
            entry["error"] = "补丁报告成功但目标文件未变化"
        results.append(entry)
    return results


CONTROLLER_RE = re.compile(r"(<script data-diagram-controls>)(.*?)(</script>)", re.S)


def write_text_lf(path: Path, text: str) -> None:
    """Write UTF-8 text with LF newlines so Windows builds match Linux CI."""
    path.write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


def normalize_tree_lf(root: Path) -> None:
    """Convert CRLF to LF in non-binary files under *root* (git apply may rewrite EOLs)."""
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        raw = path.read_bytes()
        if b"\0" in raw or b"\r\n" not in raw:
            continue
        path.write_bytes(raw.replace(b"\r\n", b"\n"))


def sync_motion_controller(out: Path) -> dict:
    """由上游控制器 + 逐行对照表生成中文控制器，写回模板与全部动效示例。

    动效示例必须与 template-motion.html 的控制器逐字节一致；上游一改控制器，
    这里自动跟进，对照表没命中的行列入报告。
    """
    table = read_json(STRINGS / "motion-controller.json", {}).get("lines", {})
    upstream_template = UPSTREAM_SKILL / "assets" / "template-motion.html"
    match = CONTROLLER_RE.search(upstream_template.read_text(encoding="utf-8"))
    if not match or not table:
        return {"updated": 0, "unused_lines": []}
    used = set()
    lines = []
    for line in match.group(2).split("\n"):
        key = line.strip()
        if key in table:
            used.add(key)
            line = line[: len(line) - len(line.lstrip())] + table[key]
        lines.append(line)
    controller = "\n".join(lines)
    updated = 0
    for path in sorted((out / "assets").glob("*.html")):
        source = path.read_text(encoding="utf-8")
        if "<script data-diagram-controls>" not in source:
            continue
        new = CONTROLLER_RE.sub(lambda m: m.group(1) + controller + m.group(3), source)
        if new != source:
            write_text_lf(path, new)
            updated += 1
    return {"updated": updated, "unused_lines": sorted(set(table) - used)}


def generate_manifests(dest_root: Path) -> list[str]:
    template = read_json(MANIFEST_TEMPLATE, None)
    if template is None:
        return []
    written = []
    for target in MANIFEST_TARGETS:
        data = dict(template)
        data["version"] = version()
        if target.startswith(".claude-plugin"):
            data.pop("interface", None)
        path = dest_root / target
        path.parent.mkdir(parents=True, exist_ok=True)
        write_text_lf(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        written.append(target)
    return written


def stamp_skill_version(out: Path) -> None:
    skill = out / "SKILL.md"
    if not skill.exists():
        return
    text = skill.read_text(encoding="utf-8")
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.strip().startswith("version:") and i < 40:
            indent = line[: len(line) - len(line.lstrip())]
            lines[i] = f'{indent}version: "{version()}"'
            break
    write_text_lf(skill, "\n".join(lines))


def build(out: Path) -> dict:
    drop = read_json(DROP, {})
    policy = read_json(POLICY, {"localize": [], "allow_english": []})
    loc_lock = read_json(LOC_LOCK, {})
    upstream_files = files_under(UPSTREAM_SKILL)
    replace_files = files_under(REPLACE)
    add_files = files_under(ADD)

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    passthrough = []
    for rel in upstream_files:
        if rel in drop:
            continue
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(UPSTREAM_SKILL / rel, dest)
        if rel not in replace_files:
            passthrough.append(rel)

    patch_results = apply_patches(out)

    orphans = []
    stale = []
    for rel in replace_files:
        src = UPSTREAM_SKILL / rel
        if not src.exists():
            orphans.append(rel)
        else:
            locked = loc_lock.get(rel, {}).get("upstream_sha256")
            if locked != sha256(src):
                stale.append(rel)
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPLACE / rel, dest)

    shadowed = []
    for rel in add_files:
        if rel in upstream_files and rel not in drop:
            shadowed.append(rel)
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ADD / rel, dest)

    stamp_skill_version(out)
    controller = sync_motion_controller(out)
    normalize_tree_lf(out)

    def matches(rel: str, patterns: list[str]) -> bool:
        return any(fnmatch.fnmatch(rel, p) for p in patterns)

    untranslated = [
        rel for rel in passthrough
        if matches(rel, policy["localize"]) and not matches(rel, policy["allow_english"])
    ]
    missing_drop = [rel for rel in drop if rel not in upstream_files]
    return {
        "version": version(),
        "upstream": {k: v for k, v in read_json(UPSTREAM_LOCK, {}).items() if k != "files"},
        "counts": {
            "upstream": len(upstream_files),
            "passthrough": len(passthrough),
            "replaced": len(replace_files),
            "added": len(add_files),
            "dropped": len(drop),
            "patches": len(patch_results),
        },
        "patches": patch_results,
        "motion_controller": controller,
        "untranslated": untranslated,
        "stale_translations": stale,
        "orphan_replacements": orphans,
        "shadowed_additions": shadowed,
        "drop_entries_without_upstream": missing_drop,
    }


def problems(report: dict) -> list[str]:
    found = []
    for entry in report["patches"]:
        if not entry["ok"]:
            found.append(f"补丁失败 {entry['patch']}: {entry.get('error', '')}")
    for line in report.get("motion_controller", {}).get("unused_lines", []):
        found.append(f"动效控制器对照行未命中（上游改了控制器文案，需更新 overlay/strings/motion-controller.json）：{line[:60]}")
    for key, label in [
        ("untranslated", "未本地化"),
        ("stale_translations", "上游已变、翻译待复核"),
        ("orphan_replacements", "上游已删除、替换文件成孤儿"),
        ("shadowed_additions", "上游新增同路径文件、与 add/ 冲突"),
        ("drop_entries_without_upstream", "drop.json 条目在上游已不存在"),
    ]:
        for rel in report[key]:
            found.append(f"{label} {rel}")
    return found


def file_bytes_lf(path: Path) -> bytes:
    raw = path.read_bytes()
    if b"\0" in raw:
        return raw
    return raw.replace(b"\r\n", b"\n")


def compare_trees(a: Path, b: Path) -> list[str]:
    fa, fb = set(files_under(a)), set(files_under(b))
    diffs = [f"仅在新构建中 {r}" for r in sorted(fa - fb)]
    diffs += [f"仅在已提交产物中 {r}" for r in sorted(fb - fa)]
    diffs += [
        f"内容不同 {r}"
        for r in sorted(fa & fb)
        if file_bytes_lf(a / r) != file_bytes_lf(b / r)
    ]
    return diffs


def relock(paths: list[str]) -> int:
    lock = read_json(LOC_LOCK, {})
    upstream_version = read_json(UPSTREAM_LOCK, {}).get("version")
    targets = paths if paths != ["--all"] else files_under(REPLACE)
    for rel in targets:
        rel = rel.removeprefix("overlay/replace/")
        src = UPSTREAM_SKILL / rel
        if not (REPLACE / rel).exists() or not src.exists():
            print(f"跳过 {rel}：overlay/replace 或上游缺少该文件")
            continue
        lock[rel] = {"upstream_sha256": sha256(src), "upstream_version": upstream_version}
        print(f"已复核 {rel} @ {upstream_version}")
    write_text_lf(LOC_LOCK, json.dumps(dict(sorted(lock.items())), ensure_ascii=False, indent=2) + "\n")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="校验已提交产物可复现")
    parser.add_argument("--strict", action="store_true", help="有任何本地化问题即失败")
    parser.add_argument("--relock", nargs="+", metavar="PATH", help="把覆盖文件标记为已按当前上游复核；--relock all 全部")
    args = parser.parse_args()
    if args.relock:
        return relock(["--all"] if args.relock == ["all"] else args.relock)

    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_out = Path(tmp) / "skill"
            report = build(tmp_out)
            diffs = compare_trees(tmp_out, OUT)
            manifests_dir = Path(tmp) / "manifests"
            generate_manifests(manifests_dir)
            for target in MANIFEST_TARGETS:
                built, committed = manifests_dir / target, ROOT / target
                if built.exists() and (
                    not committed.exists() or file_bytes_lf(built) != file_bytes_lf(committed)
                ):
                    diffs.append(f"插件清单过期 {target}")
        if diffs:
            print("FAIL skills/diagram-design-cn 与 overlay/upstream 构建结果不一致，请运行 python3 tools/build_skill.py：")
            for line in diffs[:40]:
                print(f"  - {line}")
            return 1
        print(f"OK 产物可复现（{report['version']}）")
    else:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_out = Path(tmp) / "skill"
            report = build(tmp_out)
            if OUT.exists():
                shutil.rmtree(OUT)
            shutil.copytree(tmp_out, OUT)
        generate_manifests(ROOT)
        write_text_lf(REPORT, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        c = report["counts"]
        print(
            f"构建完成 {report['version']}：透传 {c['passthrough']}，替换 {c['replaced']}，"
            f"新增 {c['added']}，剔除 {c['dropped']}，补丁 {c['patches']}"
        )

    found = problems(report)
    for line in found[:60]:
        print(f"  ~ {line}")
    if len(found) > 60:
        print(f"  ~ ……另有 {len(found) - 60} 项，见 build-report.json")
    if args.strict and found:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
