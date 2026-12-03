#!/usr/bin/env python3
"""上游同步后的差异报告：哪些上游改动自动继承，哪些需要人工本地化。

    python3 tools/sync_upstream.py && python3 tools/build_skill.py
    python3 tools/drift_report.py --base-ref HEAD --markdown drift.md --json drift.json

对比基准提交里的 UPSTREAM.lock.json 与当前工作区的 lock，按 overlay 的处理方式
给每个变化文件归类，并合并 build-report.json 里的本地化问题。
退出码：0 = 可直接合并；2 = 需要人工本地化（PR 应标 needs-localization）。
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_PREFIX = "skills/diagram-design/"
OVERLAY = ROOT / "overlay"


def read_json(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def lock_at(ref: str) -> dict:
    proc = subprocess.run(
        ["git", "show", f"{ref}:UPSTREAM.lock.json"], cwd=ROOT, capture_output=True, text=True
    )
    return json.loads(proc.stdout) if proc.returncode == 0 else {}


def patched_targets() -> dict[str, str]:
    targets = {}
    for patch in sorted((OVERLAY / "patches").glob("*.patch")):
        for line in patch.read_text(encoding="utf-8").splitlines():
            if line.startswith("+++ b/"):
                targets[line[6:].strip()] = patch.name
    return targets


DESIGN_PROTECTED_FILES = {
    "SKILL.md",
    "references/style-guide.md",
    "references/primitives-core.md",
    "references/onboarding.md",
    "references/output-spec.md",
    "references/layout-budget.md",
}

DOMAIN_LABELS = {
    "design-protected": "设计敏感（须语义合并，保护中文设计契约）",
    "type-reference": "类型规范（继承技术能力，适配中文视觉）",
    "example-asset": "示例资产（按现代中文设计重绘/适配，保三档同构）",
    "command-prompt": "命令/提示词（对齐中文入口与验收链）",
    "script-or-patch": "脚本/补丁（核验补丁语义与上游脚本兼容）",
    "auto-inherit": "自动继承",
}


def adaptation_domain(rel: str, manual: bool) -> str:
    """将上游变更路径归入中文适配域，供 sync-upstream 区分语义合并策略。"""
    if not manual:
        return "auto-inherit"
    if rel.startswith(("commands/", "prompts/")):
        return "command-prompt"
    if not rel.startswith(SKILL_PREFIX):
        return "script-or-patch"
    skill_rel = rel[len(SKILL_PREFIX):]
    if skill_rel in DESIGN_PROTECTED_FILES or skill_rel.startswith("assets/template"):
        return "design-protected"
    if skill_rel.startswith(("commands/", "prompts/")):
        return "command-prompt"
    if skill_rel.startswith("references/"):
        return "type-reference"
    if skill_rel.startswith("assets/"):
        return "example-asset"
    return "script-or-patch"


def classify(rel: str, status: str, policy: dict, patches: dict[str, str]) -> tuple[str, bool]:
    """返回 (处理方式, 是否需要人工)。rel 是镜像内路径。"""
    if not rel.startswith(SKILL_PREFIX):
        if rel.startswith("scripts/"):
            return "仓库级校验脚本，CI 自动采用", False
        if rel.startswith(("commands/", "prompts/")):
            mine = ROOT / rel
            if status == "删除":
                return "上游命令或提示词已删除，复核中文版是否仍有入口或用途", True
            return ("根目录有中文版，按本地化规范更新提示词" if mine.exists() else "按本地化规范新增中文命令或提示词"), True
        return "参考资料（ADR、变更日志、许可），按需同步说明", False
    skill_rel = rel[len(SKILL_PREFIX):]
    replaced = (OVERLAY / "replace" / skill_rel).exists()
    added = (OVERLAY / "add" / skill_rel).exists()
    if status == "删除":
        if replaced:
            return "上游已删除，overlay/replace 中的译文成为孤儿，需删除或改放 add/", True
        return "上游删除，自动跟随", False
    if added:
        return "与 overlay/add 同名冲突，需决定改为 replace 或重命名", True
    if replaced:
        return "已有中文替换，需按上游 diff 更新译文后 --relock", True
    if skill_rel in patches:
        return f"已打补丁（{patches[skill_rel]}），确认补丁语义仍成立", True
    localize = any(fnmatch.fnmatch(skill_rel, p) for p in policy.get("localize", []))
    english_ok = any(fnmatch.fnmatch(skill_rel, p) for p in policy.get("allow_english", []))
    if localize and not english_ok:
        return "需本地化的新内容（当前以英文透传）", True
    return "代码/资源透传，自动继承", False


def build_problems(report: dict) -> list[str]:
    found = [f"补丁失败：{p['patch']} {p.get('error', '')}".strip() for p in report.get("patches", []) if not p.get("ok")]
    for line in report.get("motion_controller", {}).get("unused_lines", []):
        found.append(f"动效控制器文案变了，更新 overlay/strings/motion-controller.json：{line[:80]}")
    for key, label in [
        ("untranslated", "未本地化"),
        ("stale_translations", "译文待复核"),
        ("orphan_replacements", "孤儿译文"),
        ("shadowed_additions", "add/ 同名冲突"),
        ("drop_entries_without_upstream", "drop.json 过期条目"),
    ]:
        found += [f"{label}：{rel}" for rel in report.get(key, [])]
    return found


def report(base_ref: str) -> dict:
    old, new = lock_at(base_ref), read_json(ROOT / "UPSTREAM.lock.json", {})
    old_files, new_files = old.get("files", {}), new.get("files", {})
    policy = read_json(OVERLAY / "policy.json", {})
    patches = patched_targets()
    changes = []
    for rel in sorted(set(old_files) | set(new_files)):
        if rel not in old_files:
            status = "新增"
        elif rel not in new_files:
            status = "删除"
        elif old_files[rel] != new_files[rel]:
            status = "修改"
        else:
            continue
        action, manual = classify(rel, status, policy, patches)
        domain = adaptation_domain(rel, manual)
        changes.append({
            "path": rel,
            "status": status,
            "action": action,
            "manual": manual,
            "domain": domain,
            "domain_label": DOMAIN_LABELS[domain],
        })
    build = read_json(ROOT / "build-report.json", {})
    problems = build_problems(build)
    hard = [p for p in problems if p.startswith(("补丁失败", "add/ 同名冲突", "孤儿译文"))]
    return {
        "from": {"version": old.get("version"), "commit": old.get("commit")},
        "to": {"version": new.get("version"), "commit": new.get("commit")},
        "repository": new.get("repository", ""),
        "cn_version": build.get("version"),
        "changes": changes,
        "build_problems": problems,
        "needs_localization": bool(problems) or any(c["manual"] for c in changes),
        "hard_conflicts": hard,
    }


def markdown(data: dict) -> str:
    f, t = data["from"], data["to"]
    lines = [f"## 上游同步 {f['version'] or '无'} → {t['version']}", ""]
    if f["commit"] and t["commit"] and data["repository"]:
        lines.append(f"上游对比：[{f['commit'][:7]}...{t['commit'][:7]}]({data['repository']}/compare/{f['commit']}...{t['commit']})")
        lines.append("")
    lines.append(f"中文版构建版本：`{data['cn_version']}`。upstream/ 镜像与 skills/ 产物已由工具重新生成；overlay/ 未被改动。")
    lines.append("")
    manual = [c for c in data["changes"] if c["manual"]]
    auto = [c for c in data["changes"] if not c["manual"]]
    if data["hard_conflicts"]:
        lines += ["### 冲突（合并前必须处理）", ""] + [f"- {p}" for p in data["hard_conflicts"]] + [""]
    lines += [f"### 需要人工本地化（{len(manual)}）", ""]
    lines += [
        f"- [ ] `{c['path']}`（{c['status']}｜{c['domain']}）：{c['action']}"
        for c in manual
    ] or ["无"]
    lines += ["", f"### 自动继承（{len(auto)}）", ""]
    if auto:
        lines += ["<details><summary>展开</summary>", ""]
        lines += [f"- `{c['path']}`（{c['status']}）：{c['action']}" for c in auto]
        lines += ["", "</details>"]
    else:
        lines.append("无")
    other = [p for p in data["build_problems"] if p not in data["hard_conflicts"]]
    if other:
        lines += ["", f"### 构建报告中的本地化提示（{len(other)}）", ""]
        lines += ["<details><summary>展开</summary>", ""] + [f"- {p}" for p in other] + ["", "</details>"]
    lines += [
        "",
        "### 处理步骤",
        "",
        "1. 用仓库内置的 `diagram-design-cn:sync-upstream` 续做。按 `docs/localization-guide.md` 复核提示词的触发条件、执行动作与验收；样例按 `overlay/add/references/chinese-visual-design.md` 改写和渲染。",
        "2. 在上游仓库用 `git diff <旧提交> <新提交> -- skills/diagram-design/<路径>` 查看差异。更新中文覆盖后，按已复核的路径运行 `python3 tools/build_skill.py --relock <路径>`。",
        "3. 运行 `python3 tools/maintain_upstream.py finish` 重建并验收，确认通过后把 PR 转为可评审。",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base-ref", default="HEAD", help="同步前的提交（默认 HEAD，即工作区改动前）")
    parser.add_argument("--markdown", type=Path, help="写出 PR 正文")
    parser.add_argument("--json", type=Path, help="写出机器可读摘要")
    args = parser.parse_args()
    data = report(args.base_ref)
    text = markdown(data)
    if args.markdown:
        args.markdown.write_text(text, encoding="utf-8")
    if args.json:
        args.json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.markdown:
        print(text)
    return 2 if data["needs_localization"] else 0


if __name__ == "__main__":
    sys.exit(main())
