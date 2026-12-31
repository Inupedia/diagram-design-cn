#!/usr/bin/env python3
"""在临时“上游仓库布局”下对构建产物跑上游 verify-*.py。

上游脚本硬编码 `skills/diagram-design/...`。本工具把
`skills/diagram-design-cn` 映射为该路径，再按白名单调用校验器。

    python3 tools/run_upstream_verifiers.py
    python3 tools/run_upstream_verifiers.py --only verify-git-graph.py,verify-exploded.py

色板敏感的校验器（写死上游默认色）默认跳过；可用 --include-skin 强制跑并记为警告。
"""
from __future__ import annotations

import argparse
import re
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/diagram-design-cn"
UP_SCRIPTS = ROOT / "upstream/scripts"

# 几何 / 结构为主，不依赖上游默认皮肤色值
ALLOW = [
    "verify-geometry.py",
    "verify-problem-investigation.py",
    "verify-motion.py",
    "verify-exploded.py",
    "verify-axonometric-plan.py",
    "verify-architecture-containment.py",
    "verify-architecture-delta.py",
    "verify-context-map.py",
    "verify-arc-diagram.py",
    "verify-packet-structure.py",
    "verify-procedure-chart.py",
    "verify-git-graph.py",
    "verify-route-strip.py",
    "verify-event-modeling.py",
    "verify-steps.py",
    "verify-unit-grid.py" if (UP_SCRIPTS / "verify-unit-grid.py").exists() else "",
    "verify-box-plot.py",
    "verify-beeswarm.py",
    "verify-bubble.py",
    "verify-schedule-network.py",
    "verify-service-blueprint.py",
    "verify-sbgn.py",
    "verify-requirement-traceability.py",
    "verify-mermaid-import.py",
    "verify-drawio-import.py",
    "verify-excalidraw-import.py",
    "verify-plantuml-import.py",
]
ALLOW = [name for name in ALLOW if name and (UP_SCRIPTS / name).exists()]

# 已知把上游默认色 / 英文字面量写死的脚本：默认跳过，避免中文皮肤误报
SKIN_LOCKED = {
    "verify-steps.py",
    "verify-box-plot.py",
    "verify-schedule-network.py",
    "verify-contrast.py",
    "verify-skin-polarity.py",
}

# 数据包校验器绑定上游页面模板、字体和色板。中文示例由项目检查和 e2e 验证。
UPSTREAM_FIXTURES = {"verify-packet-structure.py"}


def link_tree(work: Path) -> None:
    skill_link = work / "skills/diagram-design"
    skill_link.parent.mkdir(parents=True)
    os.symlink(SKILL, skill_link, target_is_directory=True)
    os.symlink(UP_SCRIPTS, work / "scripts", target_is_directory=True)


def run_one(work: Path, name: str) -> tuple[int, str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SKILL / "scripts")
    script = work / "scripts" / name
    if name == "verify-problem-investigation.py":
        # 上游包装器按自身真实路径定位英文示例，直接验证中文三档。
        verifier = SKILL / "scripts/verify_problem_investigation.py"
        examples = sorted((SKILL / "assets").glob("example-problem-investigation*.html"))
        proc = subprocess.run([sys.executable, str(verifier), *map(str, examples)],
                              cwd=work, capture_output=True, text=True, env=env)
        return proc.returncode, (proc.stdout + proc.stderr).strip()
    if name == "verify-context-map.py":
        # 上游脚本用 __file__.resolve() 定位 ASSETS，显式传入中文三档以真实校验中文示例。
        examples = sorted((SKILL / "assets").glob("example-architecture-context-map*.html"))
        proc = subprocess.run([sys.executable, str(UP_SCRIPTS / name), *map(str, examples)],
                              cwd=work, capture_output=True, text=True, env=env)
        return proc.returncode, (proc.stdout + proc.stderr).strip()
    if name == "verify-unit-grid.py":
        # 华夫格校验写死了英文计数句式，打孔卡三档不含英文字面量约束，显式真检中文打孔卡。
        examples = sorted((SKILL / "assets").glob("example-punch-card*.html"))
        proc = subprocess.run([sys.executable, str(UP_SCRIPTS / name), *map(str, examples)],
                              cwd=work, capture_output=True, text=True, env=env)
        return proc.returncode, (proc.stdout + proc.stderr).strip()
    cmd = [sys.executable, str(script)]
    help_text = subprocess.run([sys.executable, str(script), "-h"], cwd=work, capture_output=True, text=True, env=env).stdout
    if re.search(r"--all\b", help_text):
        cmd.append("--all")
    elif re.search(r"--shipped\b", help_text):
        cmd.append("--shipped")
    proc = subprocess.run(
        cmd,
        cwd=work,
        capture_output=True,
        text=True,
        env=env,
    )
    out = (proc.stdout + proc.stderr).strip()
    return proc.returncode, out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", help="逗号分隔的脚本名，覆盖默认白名单")
    parser.add_argument("--include-skin", action="store_true", help="也跑色板写死的校验器（失败记警告）")
    args = parser.parse_args()
    names = [n.strip() for n in args.only.split(",")] if args.only else list(ALLOW)
    if not SKILL.is_dir():
        print("FAIL 缺少构建产物 skills/diagram-design-cn，先运行 python3 tools/build_skill.py")
        return 1
    failed = []
    warned = []
    with tempfile.TemporaryDirectory(prefix="ddcn-verify-", dir=ROOT if os.name == "nt" else None) as tmp:
        work = Path(tmp)
        link_tree(work)
        for name in names:
            if name in SKIN_LOCKED and not args.include_skin and not args.only:
                print(f"SKIP {name}（色板写死，改用 --include-skin）")
                continue
            use_upstream_fixtures = name in UPSTREAM_FIXTURES
            code, out = run_one(ROOT / "upstream" if use_upstream_fixtures else work, name)
            skin = name in SKIN_LOCKED
            if code == 0:
                suffix = "（上游示例）" if use_upstream_fixtures else ""
                print(f"OK   {name}{suffix}")
            elif skin and not args.only:
                warned.append(name)
                print(f"WARN {name}（色板敏感失败，忽略）")
                if out:
                    print("\n".join(f"     {line}" for line in out.splitlines()[:8]))
            else:
                failed.append(name)
                print(f"FAIL {name}")
                if out:
                    print("\n".join(f"     {line}" for line in out.splitlines()[:20]))
    print(f"合计：失败 {len(failed)}，警告 {len(warned)}，白名单 {len(names)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
