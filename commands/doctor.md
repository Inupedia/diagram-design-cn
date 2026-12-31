---
description: 运行 diagram-design-cn 环境一次性诊断
argument-hint: "[--strict] [--json] [--host claude-code|cowork|codex|cursor|pi|auto] [--channel msedge|chrome]"
allowed-tools:
  - Read
  - Bash
  - Glob
---

按 [`skills/diagram-design-cn/references/doctor.md`](../skills/diagram-design-cn/references/doctor.md) 运行环境诊断。以该参考为唯一权威依据，不要在此重复实现其逻辑。

完整参数字符串：`$ARGUMENTS`

默认用 `--host auto` 推断宿主，检查安装渠道、市场版本、Pi 固定版本与 Cowork 组织镜像。Pi 无法自动识别时可传 `--host pi`。

## 必须行为

1. 定位并执行 `references/doctor.md` 中的精确检查项与输出契约。
2. 保持只读：不安装依赖、不编辑文件、不运行破坏性 git 操作。
3. 某条检查命令失败时，记录 stderr，按参考将该项标为 `warn` 或 `fail`，并继续其余检查。
4. 打印紧凑摘要行与各检查状态；仅在需要时附上后续操作建议。
5. 传入 `--json` 时，追加参考定义的 JSON 结构块。

只报告本次运行中已核实的结果。
