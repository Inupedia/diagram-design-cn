---
name: sync-upstream
description: 同步 diagram-design-cn 仓库到最新上游 diagram-design 或指定 ref，更新中文覆盖、README 插图和画廊并跑验收。用于维护本仓库的上游更新。
---

# 同步上游

在仓库根目录运行命令。用 `.venv/bin/python`，没有则用 `python3`。缺依赖时建 `.venv`，安装 `requirements-dev.txt`，再运行 `python -m playwright install chromium`。

1. 查 `git status --short --branch`。续做已有同步就运行 `python3 tools/maintain_upstream.py review`，按需加 `--base-ref <同步前提交>`。全新同步保留用户在做的改动，必要时用独立 worktree。运行 `python3 tools/maintain_upstream.py prepare`。默认跟上游 main，用户指定版本则加 `--ref <ref>`。无更新即结束。有更新时用 `git switch -c codex/upstream-<版本>` 在本地同步分支继续。
2. 先看 `upstream/CHANGELOG.md` 的增量，再读 `review` 列出的差异。用 `git diff -- upstream/<路径>` 查看修改，新增文件直接读；有中文内容才看 [本地化规范](../../../docs/localization-guide.md)。修改 `overlay/`，已有补丁检查语义，修改后按已复核路径执行 `python3 tools/build_skill.py --relock <技能内路径> ...`，包括已核对的上游画廊变更。镜像由同步脚本维护，技能产物由构建维护。
3. 类型增减时补齐类型路由、catalog、三档样例和 README 缩略图清单，并更新相关计数断言。只读新增类型的参考和示例。更新 `CHANGELOG.md`。同一上游版本下若镜像内容变化并需区分中文版产物，递增中文修订号。
4. 执行 `python3 tools/maintain_upstream.py finish`，由脚本重建技能、画廊、README 版本与类型数、变更的缩略图，并跑完整验收。失败时先修报出的步骤，再重跑该步骤或 finish。只读取失败摘要，历史样式偏差按维护手册的 CI 范围处理。
5. 检查 `git diff --check` 和变更摘要，提交本地分支并报告版本、提交和验收结果。推送、开 PR 或发布按用户授权执行。
