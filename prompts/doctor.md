---
description: 运行 diagram-design-cn 环境诊断
argument-hint: "[--strict] [--json] [--host claude-code|cowork|codex|cursor|pi|auto] [--channel msedge|chrome]"
---

定位已安装的 `diagram-design-cn` 技能，读取其 `references/doctor.md`，按其中契约运行一次性环境诊断。以该参考为唯一权威依据。

完整参数字符串：`$ARGUMENTS`

默认用 `--host auto` 推断宿主，检查安装渠道、市场版本、Pi 固定版本和 Cowork 组织镜像。Pi 无法自动识别时可传 `--host pi`。

## 必须行为

1. 执行参考中的全部检查项，输出紧凑摘要与各检查状态。
2. 保持只读：不安装依赖、不编辑仓库文件。
3. 检查失败时捕获 stderr，标 `warn` 或 `fail` 后继续。
4. 传入 `--json` 时附上参考定义的 JSON 结构块。

只报告本次核实的结果。
