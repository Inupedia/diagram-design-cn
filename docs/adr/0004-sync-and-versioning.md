# ADR 0004：上游同步与版本号

## 状态

已采纳

## 背景

上游约每周数十提交，无稳定 git tag，版本写在插件清单。需要可重复、可审阅的同步，且不能覆盖进行中的本地化。

## 决策

- 版本：`<上游版本>-cn.<修订>`，修订在 `overlay/release.json`；上游版本变化时修订归 1。
- 每周 / 手动 workflow：dry-run → 新分支 `upstream-sync/v<ver>` → 同步与构建 → `drift_report.py` → draft PR；有本地化问题打 `needs-localization`。
- 同名分支已存在则跳过；永不 force push。

## 后果

- 维护者在 PR 里按清单更新 replace 译文并 relock，再转正式评审。
- 未配置 `SYNC_TOKEN` 时，用 `GITHUB_TOKEN` 开的 PR 可能不触发 CI。
