# 变更记录

## 2.6.308-cn.1 — 2027-01-02

- **同步上游 [2.6.308](https://github.com/cathrynlavery/diagram-design/commit/d11bed3ec1e1da14d7c35999b493090a4f28f69a)**（`2.6.306 → 2.6.308`）：
  - **Excalidraw 导入树形候选判定收敛**：`excalidraw_extract.py` 在推断 `type_candidates` 时新增父节点入度检查（每个节点至多一个父节点，双向/无向边双端计入），排除单入口分叉后再汇合至共享子节点的有向无环图误判为 `tree`，同时保留同一父子间并行箭头与悬空箭头对 `tree` 的兼容；同步在 `references/import-excalidraw.md` 明确“无分支再汇合”选型条件并接入上游新增 `check_tree_candidates` 校验。
  - **脚本位置边界与 Windows `python` 解释器指引**：同步 `SKILL.md`“两类脚本位置”分段说明（随技能包分发脚本从已安装技能目录调用，按类型 `verify-*`、`test-verify-*`、`lint-*`、`build-*` 仅在仓库检出目录运行；继续保持剔除 `report_issue.py` 的本地草稿反馈策略），并补充 Windows 上 `python3` 唤起 Microsoft Store 或错选解释器时改用当前激活环境 `python`（3.10+）的跨平台指引。

## 2.6.306-cn.1 — 2026-12-31

- **同步上游 [2.6.306](https://github.com/cathrynlavery/diagram-design/commit/faa9d4fdd6a57736fa5061c33e97e0e6ce86b16f)**（`2.6.286 → 2.6.306`）：
  - **新增第 12 个语义模式“上下文映射图（Context map）”及三档本土化示例**：在架构图（Architecture）上通过 `data-diagram-type="context-map"` 与 `data-cm-*` 契约表达 DDD 限界上下文与团队/模型协作关系（`OHS`/`PL`/`CF`/`ACL`/`SUPPLIER`/`CUSTOMER`/`PARTNERSHIP`/`SHARED KERNEL` 与 `Separate Ways` 图注）；本土化重绘“在线商城六个限界上下文（核心域订单交易）”浅色、深色、讲解三档示例（`assets/example-architecture-context-map*.html`），接入 `catalog.json`、公开缩略图 `screenshots/architecture-context-map.png` 与上游校验器 `verify-context-map.py`。
  - **单元格图新增“打孔卡（Punch card）”二维矩阵变体及三档本土化示例**：在 `references/type-unit-grid.md` 与 `visual-type-guide.md` 补充 `data-unit-variant="punch-card"` 面积比例圆点矩阵与 3 圆点大小图例规范；本土化重绘“一周各时段生产发布频次（周四 15～18 点达 24 次峰值）”三档示例（`assets/example-punch-card*.html`），接入 `catalog.json`、公开缩略图 `screenshots/punch-card.png` 与升级后的 `verify-unit-grid.py`。
  - **导出沙箱、浏览器渠道探测与安全加固**：同步 `doctor.md`、`commands/doctor.md`、`prompts/doctor.md` 与 `references/export.md`、`commands/export-diagram.md`、`prompts/export-diagram.md`——新增 `--channel msedge|chrome` 本机已装 Chromium 渠道探测与显式导出支持、导出过程 stderr 警告透传、Chromium 沙箱优先启动与 DNS/请求白名单策略，以及 `export_svg.py` 16 MiB 上限/符号链接与未闭合标记防御。
  - **补丁与类型参考同步**：更新 `export_svg.patch`、`mcp_server.patch`、`self_check.patch`（继续保持中文离线 `@font-face` 子集内嵌、零远程 Google Fonts `@import`，同时保留上游 `extra_imports`、stderr 警告透传与 ReDoS 防护）；同步 `import-plantuml.md`（>20 层嵌套标记上限）、`type-git-graph.md`（空列最大列号独立上限）、`type-loop.md`、`type-scatter.md`（箱线图无条件 CSS 淡出拦截）与 `type-schedule-network.md`（viewBox 高度下限 692px）。

## 2.6.286-cn.2 — 2026-12-28

- **消除第三方内容暴露（Snyk `W011` 间接提示注入告警）并收口纯离线信任边界**：
  - 明确 `SKILL.md` 默认必经主流程仅基于当前对话需求或当前工作区自有代码与结构化事实离线制图，不发起任何网络请求，也不读取外部网页或第三方文档。
  - 将 `SKILL.md` §11、`references/import-{drawio,mermaid,excalidraw,plantuml}.md` 及对应命令/提示词收敛为按需启用的“工作区自有本地图表源码离线重绘”可选分支（仅经本地确定性提取器输出结构 IR），清理第三方来源表述。
  - 将 `references/onboarding.md` 与 `references/style-guide.md` 品牌接入收敛为纯本地离线方式（工作区结构化 CSS/SCSS/JSON 令牌目录、粘贴色值或本地预设档案），移除在线抓取外部网站的 `agent-browser` / `fetch` 流程，并将辅助文档外链改为被动事实说明，新增打包防退化回归测试。

## 2.6.286-cn.1 — 2026-12-28

- **同步上游 [2.6.286](https://github.com/cathrynlavery/diagram-design/commit/987b52658a9dd4f1677a9fdd44c26c41d259bda4)**（`2.6.275 → 2.6.286`）：
  - **新增第 11 个语义模式“线路条带图（Route strip）”及三档本土化示例（#252）**：在时间线（Timeline）上按比例排布线性资产沿线站点、跨度长度、实测/预估引出点与双斜杠轴折断；本土化重绘“园区北环主干光缆（2,989 米）”标准、深色、讲解三档示例（`assets/example-timeline-route-strip*.html`），接入 `catalog.json`、公开缩略图 `screenshots/timeline-route-strip.png` 及上游几何校验器 `verify-route-strip.py`。
  - **长泳道重复背景道名与本土化示例**：在 `references/type-swimlane.md` 新增超过 500 单位长泳道每隔 400/600 单位重复浅灰背景道名（`aria-hidden="true"`）规范，适配为中文无衬线 16px 自然字距（拒绝拉丁 `0.18em` 大字距），并新增“跨部门研发采购立项至三单匹配打款”纵向长泳道示例（`assets/example-swimlane-long.html`）。
  - **真实代码库架构图的证据台账规范**：在 `references/type-architecture.md` 与 `type-data-flow.md` 新增“绘制真实代码库的架构图”（核心铁律“无证据，不画线”、九条规则、证据查找顺序、对话交付证据台账 Claims ledger 及既有架构图四步审计法）。
  - **`SKILL.md` 正文 24,000 字节上限渐进式拆分（#589）**：跟随上游 ADR 0004 将 56 类视觉路由表、通用反模式/核心基元/品味门、问题反馈拆分为 `references/visual-type-guide.md`、`references/drawing-checklist.md` 与 `references/reporting.md`（反馈继续保持本地脱敏草稿，不内置 `report_issue.py`），避免宿主环境在 24KB 处截断入口提示词，并在 `tools/check_project.py` 固化 24,000 字节硬门禁。
  - **导出、MCP 质量门与 draw.io 提取升级**：`mcp_server.py` 的 `export` 动作在写出前强制执行质量门（含离线 `self_check`、几何检查与中文规则硬错误）；`export_svg.py` 增加 CLI UTF-8 输出流兼容并更新 `export_svg.patch` 继续保持零远程 `@import`；`drawio_extract.py` 支持块级 HTML 标签断行与同首行端点消歧；同步全无衬线品牌匹配时 `title` 与 `callout` 共用品牌标题字族的规则。

## 2.6.275-cn.1 — 2026-12-22

- **同步上游 [2.6.275](https://github.com/cathrynlavery/diagram-design/commit/95425ddeaa260935288e498ac36f1a8a7cbd90e6)**（`2.6.262 → 2.6.275`）：
  - **导入默认 `balanced` 细节预算对齐标准复杂度上限（#673）**：统一将 `SKILL.md`、`references/output-spec.md`、4 份导入命令（`commands/import-{drawio,excalidraw,mermaid,plantuml}.md`）及 `references/import-{drawio,mermaid}.md` 与 `example-import-drawio-full.html` 讲解卡中的 `balanced` 预算收口为 `≤ 9` 节点、`≤ 12` 连线，消除此前 `≤ 12` / `≤ 16` 与标准预算之间的口径不一致。
  - **手动品牌接入与品牌交接走完整角色校验流程（#672）**：更新 `references/onboarding.md` 与 `references/style-guide.md`，要求手动输入令牌与品牌交接（Brand handoff）将颜色和字体映射到生效语义角色与排版角色、执行第 3 步对比度与约束检查并预览第 4 步“旧值 → 新值”提案（未获批准的角色保持原值），再写入本张成品或 JSON 品牌档案，不新增未解析的自定义区块，也不改写技能安装目录。
  - **`default` 品牌档案始终同步最新出厂默认（#669）**：更新 `references/profiles.md`，明确中文版 `load default`、`reset` 与 `.diagram-design` 的 `profile: default` 每次均直接读取并校验当前技能包最新 `styles/default.json`（技能更新后自动同步，不因旧版冻结快照滞后，且绝不将自定义配置误标为 `default`）。

## 2.6.262-cn.1 — 2026-12-16

- **同步上游 [2.6.262](https://github.com/cathrynlavery/diagram-design/commit/f2013f5efdaedc65706aaf4fecedce7687c1223e)**（`2.6.235 → 2.6.262`）：
  - **独立 SVG 导出补齐固有尺寸**：`export_svg.py` 校验根 `viewBox` 后，对同时缺少 `width`/`height` 的独立 `<svg>` 自动写入对应固有宽高（如 `width="1000" height="360"`），便于 Gapplin 等桌面 SVG 查看器按真实比例缩放；继续保持中文离线 `@font-face` 内嵌、零 Google Fonts `@import`。
  - **自由标签与遮罩标签碰撞检测**：`self_check.py` 新增 `check_free_text_collisions`，除盒内文字溢出外，同步拦截撞进相邻节点盒或与同行兄弟标签重叠的自由/纸色遮罩标签；`verify_geometry.py` 增强内联 CSS 与 `<g>` 组继承 `marker-start`/`marker-end` 识别；`plantuml_extract.py` 修复并行无向边误判环与 `isdecimal()` 处理。
  - **区分随技能包分发脚本与仓库维护脚本**：在 `SKILL.md` 新增“两类脚本位置”说明（按中文安装版真实脚本清单列出，不含已剔除的 `report_issue.py`），并统一更新 `animation.md`、`export.md`、`export-registry.md`、`output-spec.md`、`style-guide.md` 与 4 份类型参考文档中的脚本路径。
- **重绘并刷新状态机三档示例（`example-state*`）与公开缩略图**：修复 `svg min-width`（`900px → 1000px`）使 360px 窄屏最小汉字达 11px，修正起点/终点圆边界余量、提升节点名与转移标签至 14px/11px 并垂直居中，三档几何完全同构并同步更新 `screenshots/state.png`。

## 2.6.235-cn.2 — 2026-12-12

- **全面升级至国内主流产品设计语言**：默认色板由欧美 SaaS 靛紫（`#4f46e5`）迁移至国内一线设计体系（飞书、钉钉、阿里云、Arco / TDesign / AntV）同色域的**科技蓝焦点色**（浅色 `#1452e6` / 深色 `#5b95ff`）+ 冷灰中性墨（`#1d2129` / `#4e5969` / `#646e7d`）+ 浅灰表面（`#f7f8fa`）+ 高辨识度五色系列色板（绿 / 橙 / 红 / 青 / 紫），浅深两档全部文字角色均满足 WCAG AA ≥ 4.5:1，插件清单 `brandColor` 同步更新。
- **数字排版、旁注字体与大陆国标标点规范化**：柱值、坐标刻度、日期、百分比与 KPI 统一改用无衬线黑体（`Noto Sans SC`），等宽字体严格收敛至端口、命令、URL、SQL 类型与位偏移等纯技术串；默认旁注（`callout`）与图例标签（`legend-label`）统一为无衬线正体，移除时间线等装饰性大号年份水印；全仓引号统一为大陆国标（GB/T 15834）`“”` / `‘’`，数值范围统一为 `～`、年份起止统一为 `—`，新增幂等规范工具 `tools/localize_examples.py` 并接入 `zh_check.py` 与 `eval_diagram.py` 防退化门禁。
- **数据图版式与财务语义本土化**：消除全画廊数据图（折线、瀑布、散点、气泡、斜率、凹凸、山脊、流图、热力、金字塔、Wardley 等）中逼读者歪头的 `rotate(-90)` 旋转中文纵轴标题，统一改为绘图区左上横排单位行；在 `style-guide.md` 与瀑布图示例中落实国内财务“红涨绿跌”与“万元/月”预算对账约定。
- **全画廊 56 种类型（277 份示例页）场景与措辞深度去翻译腔**：逐类将欧美默认占位场景与直译话术升级为国内真实工程与业务语境（通义千问 / DeepSeek、MySQL / StarRocks / Apache Doris、SeaTunnel / Flink CDC、小程序、企微 / 飞书协同、微信支付 / 支付宝收单类图、ODS–ADS 双 11 数仓五层治理、《个保法》与等保 2.0 需求追溯、“标准化交付路径”替代“安全铺装路”等），同步更新全部 `type-*.md`、导入源文件与回归题库。
- **补齐全部宿主命令、提示词与展示门面汉化**：完整汉化此前遗漏英文原文的 8 份 `commands/*.md` 与 `prompts/*.md`（共 13 份命令与提示词全部对齐中文运行时脚本），升级在线画廊壳（`assets/index.html`）中文界面与 README 头图、分步动效 GIF 及全部公开缩略图。

## 2.6.235-cn.1 — 2026-12-12

- 新增订单履约交互拓扑，支持按协议筛选、键盘追踪、固定服务与切换主题。打印或禁用脚本时保留完整连接和服务说明。
- 依赖图新增问题调查模式与工单重开示例，提供标准、深色和讲解版。自检与 MCP 可检查证据汇合、箭头端点和唯一汇总问题。
- 同步几何标签解析与 Windows 控制台兼容修复。

## 2.6.219-cn.2 — 2026-12-10

- 安装包移除问题反馈脚本。反馈只用最小复现信息在对话中起草，由用户在 GitHub 手动查重和提交。增加打包回归检查，防止后续同步恢复该脚本。

## 2.6.219-cn.1 — 2026-12-10

- Mermaid 导入新增桑基图、UML 类图与 Git 分支图，补齐中文命令和保真规则。三张画廊示例更新标准、深色和讲解档，附可提取源码，并重渲公开缩略图。
- 环境诊断新增宿主、安装渠道、市场版本、Pi 版本固定和 Cowork 组织镜像检查。

## 2.6.210-cn.1 — 2026-12-09

- 同步上游 2.6.210。新增蓝图、灰阶印刷和石墨预设，接入项目品牌档案与成品换色，画廊提供三套浅色、深色与讲解对照以及公开缩略图。
- 单图 PDF 保留祖先样式和共享 SVG 定义。导入改进覆盖 draw.io 压缩页 XML 诊断、Excalidraw 连线画布边界和 PlantUML 无向与双向关系。同步更新三个中文导入示例的窄屏阅读和画廊缩略图。
- 补齐无人值守的默认样式说明，继承问题反馈工具的 UTF-8 兼容处理与上游几何、对比度校验更新。

## 2.6.194-cn.1 — 2026-12-07

- 同步上游 [2.6.194](https://github.com/cathrynlavery/diagram-design/commit/bba73a8115d619bf7b48256b1bf81d5351f26463)：纯中文文件名支持直接导出独立 SVG（自动生成互不冲突的 CSS 作用域与定义 ID），并继续内嵌中文字体以保持离线可用。
- 在技能入口、导出参考与画廊讲解档补齐中文文件名工作流，并新增端到端回归测试验证不同中文源文件名导出的 SVG 命名空间、箭头引用与内嵌字体互不冲突。
- 明确疑似上游安全问题通过私有表单反馈，并将上游 Hermes 安装扫描规则（`html_comment_injection` / `send_to_url`）直接接入中文技能包回归测试（`tests/test_package.py`）。
- 刷新画廊「线上告警分流」标准、深色和讲解三档：压缩画幅、分支直接标注处置条件、统一标题与主轨焦点，并重渲 README 流程图缩略图。
- 更新 `sync-upstream` 同步流程，要求逐项记录中文适配和画廊影响，并按受影响卡片核验公开缩略图与实际渲染结果。

## 2.6.192-cn.4 — 2026-12-04

- 全仓提示词冲突清零：审计并清理 `type-architecture.md`、`layout-budget.md`、`onboarding.md` 及 30 份 `type-*.md` 中的新旧规则冲突（去除残留左上角微框、32px 数字水印、`0.3em`/`0.12em` 中文大字距与「遮罩骑线」矛盾），并在 `eval_diagram.py --audit-prompts` 与 `maintain_upstream.py verify` 中固化为硬门禁。
- 增强设计判断与构图多样性：将 `chinese-visual-design.md` 升级为「默认视觉基线 + 五类构图决策矩阵」，`layout-budget.md` 与 `SKILL.md` 升级为三档弹性复杂度（Compact / Standard / Comprehensive）与四层渐进式加载（L0–L3）。
- 闭环评测与可追溯同步：`eval_diagram.py` 接入回归题库 `must_include` 内容保真校验、`--render` PNG 导出并修复无汉字时 `minCjkScreenPx: None` 边界问题；`maintain_upstream.py` 新增 `review --init-record` / `verify-record` 语义合并记录并与构建门禁联动。

## 2.6.192-cn.3 — 2026-12-03

- 全画廊 256 个示例页整体升级到现代中文设计体系（`tools/modernize_gallery_pages.py`）：全部非主题皮肤页统一升级为无衬线 600 标题、自然中文紧凑字距（全画廊中文大字距 149→0、旧版衬线 H1 218→0），并补齐局部横向滚动容器（`.diagram-container`）与窄屏/打印适配。
- 清理剩余 5 组高频类型的旧视觉示例（`high-level` 去除政企深色大箭头横幅与角落微框、`swimlane` 恢复自然中文泳道与标签净空、`steps` 升级为紧凑五卡片现代信息图、`timeline` 与 `sequence` 统一无衬线标题与响应式容器），共重绘 15 份三档同构示例并同步更新对应 `type-*.md` 提示词。
- 在 `chinese-visual-design.md` 补充正反案例审美对照表，明确「为什么更好」的视觉判断依据。
- 新增轻量级中文回归题库（`evals/regression-prompts.json`）与多维评分脚本（`tools/eval_diagram.py`），并接入 `sync-upstream` 验收流程与全画廊防退化自动化测试。

## 2.6.192-cn.2 — 2026-12-03

- 建立独立的《中文图表视觉设计契约》（`references/chinese-visual-design.md`）：提炼现代中文构图骨架、微表面层级、去 Visio 化节点表达、自然字距（`0`–`0.04em`）与按需图例策略，鼓励内容驱动构图而非机械套模板。
- 升级现代中文默认色板（`styles/default.json`）：纯净中性墨 `#14171f` + 轻表面 `#f6f7f9` + 现代靛蓝焦点 `#4f46e5` + 暗黑曜石底 `#0c0e14`，浅深两档全部文字角色（含 `soft`）均达 WCAG AA ≥ 4.5:1，并同步迁移全画廊默认色。
- 重绘架构图、流程图、分层堆叠图与柱状图四组旗舰示例（标准 / 深色 / 讲解三档同构），升级 `SKILL.md`、`style-guide.md`、`primitives-core.md` 及重点类型提示词，消除跨文件规则冲突。
- 升级 `sync-upstream` Skill、`docs/localization-guide.md` 与 `tools/drift_report.py`：引入双层主权模型与 6 类中文适配域（`design-protected` / `type-reference` / `example-asset` 等），支持上游增量语义合并与设计契约长期保护。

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
