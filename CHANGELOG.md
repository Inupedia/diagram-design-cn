# 变更记录

## 2.6.185-cn.1 — 2026-12-01

首个公开发布。

- 上游镜像 [diagram-design](https://github.com/cathrynlavery/diagram-design) **2.6.185**（`c2ca51d`）
- **54** 种类型，标准 / 深色 / 讲解三变体；保留思维导图、哑铃图；吸收上游新增类型与变体
- 中文运行时：`check.py` / `embed_fonts.py` / `export.py` / `cjk_metrics.py` / `zh_check.py` / MCP 钩子
- 字体：Noto Sans/Serif SC + Geist Mono；示例不内嵌，导出与 Pages 自动内嵌
- 工具链：`sync_upstream.py`、`build_skill.py`、`drift_report.py`、画廊、e2e、CI / Pages / 上游同步 workflow
- 参考中文实践来自 [diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh)，已按本仓库 overlay 架构重做
