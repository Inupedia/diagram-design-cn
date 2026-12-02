# 变更记录

## 2.6.192-cn.1 — 2026-12-02

- 同步上游 [2.6.192](https://github.com/cathrynlavery/diagram-design/commit/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6)，继承弧线图与动效校验修复。
- 新增数据包结构图与办事流程图，各含标准、深色、讲解三档，中文技能共 56 种类型。
- 支持办事流程图注册表和连线导出，加入技能问题反馈入口。

## 2.6.185-cn.2 — 2026-12-01

审美校准（画廊壳 + 默认色板）。

- 去掉淡紫 AI 纸面（`#f3f2ff`），改为冷纸 `#eef1f6` + 单点钴蓝 `#1d4ed8`
- 画廊页改版：品牌前置、分栏舞台、柔和氛围渐变；色值仍落在样式指南闭集
- 重渲 54 张 README / 公开缩略图

## 2.6.185-cn.1 — 2026-12-01

首个公开发布。

- 上游镜像 [diagram-design](https://github.com/cathrynlavery/diagram-design) **2.6.185**（`c2ca51d`）
- **54** 种类型，标准 / 深色 / 讲解三变体；保留思维导图、哑铃图；吸收上游新增类型与变体
- 中文运行时：`check.py` / `embed_fonts.py` / `export.py` / `cjk_metrics.py` / `zh_check.py` / MCP 钩子
- 字体：Noto Sans/Serif SC + Geist Mono；示例不内嵌，导出与 Pages 自动内嵌
- 工具链：`sync_upstream.py`、`build_skill.py`、`drift_report.py`、画廊、e2e、CI / Pages / 上游同步 workflow
- 参考中文实践来自 [diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh)，已按本仓库 overlay 架构重做
