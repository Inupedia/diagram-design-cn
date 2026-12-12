# 本地化规范

本文是 overlay/ 中文覆盖层的写作与验收标准。新增或更新任何中文文件前先读一遍。

生成端与同步端共用[中文视觉设计](../overlay/add/references/chinese-visual-design.md)。它规定默认标题、阅读顺序和对照样例。图表类型规则与用户指定的品牌及投放场景仍按各自入口执行。

## 1. 放在哪里

| 情况 | 位置 | 说明 |
|---|---|---|
| 上游有同路径文件，中文整体替换 | `overlay/replace/<技能内路径>` | 写完运行 `python3 tools/build_skill.py --relock <路径>`，记录所对应的上游版本 |
| 中文版独有文件 | `overlay/add/<技能内路径>` | 上游日后出现同名文件时构建会报冲突 |
| 上游脚本必须改动 | `overlay/patches/*.patch` | 只改几行；逻辑写进 `overlay/add/scripts/cn_hooks.py` |
| 不随技能分发的上游文件 | `overlay/drop.json` | 写明原因 |

`upstream/` 与 `skills/diagram-design-cn/` 都不手改：前者由 `tools/sync_upstream.py` 写入，后者由 `tools/build_skill.py` 生成。

## 2. 参考文档（references/*.md、SKILL.md）

- **能力逐段对齐**。沿用上游章节与表格顺序，核对触发语义、前置条件、脚本参数、文件结构和验收边界。面向读者的示例、版面与用语依中文版规范改写；跨类型的中文视觉决策集中写入中文视觉设计。
- **代码与标识符不翻译**：`data-*` 属性、CSS 类名、坐标、十六进制色值、脚本参数、文件名保持原样。代码块中的 SVG 示例里，人类可读文字改成中文，字体栈改成中文栈（见第 4 节）。
- **色值以角色称呼**：写“accent（焦点色）”“ink”“muted”，具体值引用 `styles/default.json`，不复制上游默认皮肤的十六进制值（上游 `#bf4520` 等在中文版不是默认值）。
- **工具名对齐中文版运行时**：
  - 质量门：`python3 <技能目录>/scripts/check.py 图.html`（内部跑上游 `self_check.py --offline`、`verify_geometry.py` 和中文 `zh_check.py`）
  - 字体内嵌：`python3 <技能目录>/scripts/embed_fonts.py 图.html [--font 字体文件]`
  - 导出：`python3 <技能目录>/scripts/export.py 图.html --format svg|png|pdf`
  - 文字宽度：`python3 <技能目录>/scripts/cjk_metrics.py "文字" --size 14 --weight 600 --box 160`
  - 屏幕阅读检查：`reading_check.py`；数据与导入保真：`content_check.py`
  - 导入：`mermaid_extract.py`、`drawio_extract.py`、`plantuml_extract.py`、`excalidraw_extract.py`
  - MCP：`mcp_server.py`（`check` / `render` / `export`）
- **不出现 Google Fonts、Geist（无衬线）、Instrument Serif** 作为推荐字体；中文版字体策略见第 4 节。上游讲韩文、繁体的宽度规则可以保留为“其他文字”说明。
- **语气**：直接、可执行，用“做 / 不做”，不写营销腔；术语首次出现时括注英文，如“泳道图（Swimlane）”。

### 提示词复核与语义合并矩阵

适用于 `SKILL.md`、`references/*.md`、`commands/*.md`、`prompts/*.md`。每次同步上游必须遵守**双层主权原则**：继承上游技术能力，保护中文视觉设计契约，禁止机械直译覆盖已有审美升级。

| 上游变更域（`drift_report` 分类） | 应继承（吸收进中文版） | 须保护 / 中文适配（不得机械覆盖） |
|---|---|---|
| `design-protected`（`SKILL.md`、`style-guide.md`、`primitives-core.md`、`template*.html` 等） | 新语义模式、连线/几何硬规则、导出与 MCP 参数、无障碍与安全门禁、复杂度预算调整 | `styles/default.json` 现代中文色板、无衬线 600 标题、中文自然字距（`0`–`0.04em`）、构图自由度、去 Visio 化（不强制每盒贴角落微标签、图例按需出现）、本地字体内嵌与离线契约 |
| `type-reference`（`type-*.md`、`semantic-patterns.md`、`import-*.md` 等） | 新类型语法、数据公式、几何校验契约、提取器参数与边界条件 | 示例场景与中文短语文案、自然字距、现代构图指引；删除与 `primitives-core.md` 或 `chinese-visual-design.md` 冲突的旧写法 |
| `example-asset`（`assets/example-*.html`） | 新类型/变体的结构完整性、数据保真、无障碍与几何正确性 | 按[中文视觉设计](../overlay/add/references/chinese-visual-design.md)重绘或适配为现代中文构图与本土真实业务场景，保持 `std`/`dark`/`full` 三档几何同构 |
| `command-prompt`（`commands/*.md`、`prompts/*.md`） | 触发语义、参数契约、执行步骤 | 改写为中文运行时脚本（`check.py`/`embed_fonts.py`/`export.py`）与中文质量门 |
| `script-or-patch`（`scripts/*`） | 上游校验器、提取器与导出修复 | 核验 `overlay/patches/*.patch` 语义仍成立，逻辑保持在 `overlay/add/scripts/cn_hooks.py` |

**提示词卫生纪律（每次同步必查）**：

- **渐进式加载**：`SKILL.md` 保持精简与路由职责，控制 LF 字节数在上游上限内，不把类型细节倒灌回入口。
- **零冲突、零冗余**：跨文件规则以唯一事实来源为准（颜色与字阶在 `style-guide.md`、视觉审美与构图在 `chinese-visual-design.md`、SVG 标记与连线硬规则在 `primitives-core.md`），不互相打架（例如箭头标签净空与压线冲突），不机械堆砌重复模板命令。
- **保留创作自由**：清楚区分“硬边界（保真、字号 ≥ 10px、连线规则、色板闭集、无障碍）”与“设计引导（构图、节点形态、图例取舍）”，避免过度约束把智能体锁死在老式 Visio 模具里。
- 示例话术围绕用户动作、实际对象和图中结论。短标题示例“订单履约流程图” → “订单付款后，谁接手发货？”。没有数据支撑的标题用问题或比较主题。

## 3. 术语表

| 英文 | 中文 | 英文 | 中文 |
|---|---|---|---|
| node | 节点 | zone / container | 分区 / 容器 |
| connector / arrow | 连线 / 箭头 | label mask | 标签遮罩 |
| legend | 图例 | callout / annotation | 旁注 |
| eyebrow | 眉题 | accent / focal | 焦点色 / 焦点 |
| full (variant) | 讲解版 | dark (variant) | 深色版 |
| skin | 皮肤 | profile | 品牌档案 |
| semantic pattern | 语义模式 | grammar | 语法 |
| swimlane | 泳道 | lifeline | 生命线 |
| viewBox | viewBox | port | 端口 |
| motion / reveal / step | 动效 / 逐步显现 / 分步 | static frame | 静态画面 |

图表类型的中文名以 `references/catalog.json` 为准。

## 4. 示例 HTML（assets/*.html）

### 4.1 骨架

- `<html lang="zh-CN">`；`<title>` 与可见 `h1` 为中文。
- `:root` 三栈原样使用：

```css
--font-sans:  'Noto Sans SC', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif;
--font-serif: 'Noto Serif SC', 'Songti SC', 'SimSun', serif;
--font-mono:  'Geist Mono', 'Noto Sans SC', ui-monospace, 'SF Mono', Menlo, monospace;
```

- SVG 内文字写字面字体栈（`font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"`），不用 `var()`；SVG 内不放 `<style>`。
- 颜色只取 `styles/default.json` 的值（浅色 / 深色两套）及其 rgba 形式；透明度只用 α 梯子档位（见 style-guide）。
- 无障碍：`<svg role="img" aria-labelledby="{文件名}-title {文件名}-desc">`，首子元素 `<title id="{文件名}-title">`，其后 `<desc id="{文件名}-desc">`，文件名不含 `.html`。
- **源文件不内嵌字体**（没有 `/*fonts:begin*/` 块）。示例是给 Agent 读的模板，base64 会浪费上下文；画廊构建时统一内嵌。
- 不引用任何远程资源。

### 4.2 中文排版

- 含汉字的文字 ≥ 10px；节点名 12～14px / 600，次级说明 11～12px。
- 中英文、中文与数字之间加空格：“Kafka 集群”“第 3 周”。标点用全角：，。：；（）“”。引号按大陆国标用 “ ”（嵌套 ‘ ’），不用港台 / 日文直角引号；数值范围写 `～`，年份起止写 `—`；大数写“万 / 亿”，金额写 `¥` 或“万元”。
- 数值（柱值、刻度、日期、百分比）用黑体字面栈，等宽只给端口、命令、URL、字段类型；中文轴题横排放在绘图区左上，不用 `rotate(-90)`。
- 场景与占位名用国内读者熟悉的对象（通义千问 / DeepSeek、MySQL、企业微信 / 钉钉 / 飞书、微信支付 / 支付宝、小程序等），措辞去翻译腔，细则见[中文视觉设计](../overlay/add/references/chinese-visual-design.md) §4“本土语境”。
- 从上游引入或新增示例后，先运行 `python3 tools/localize_examples.py` 统一引号、范围号与数值字体（幂等；`--check` 只报告），再人工改场景和措辞。新色值迁移用 `tools/retheme_palette.py`。
- 中文页眉、分区标签与箭头标签均采用自然字距（`0`–`0.04em`），禁止标语式大字距；眉题只在补充时间、范围、环境等信息时加入。
- 节点以中文排版为主角，不强求每个节点左上角贴微型方框短码；自明图表可省略底部图例条。
- 定框宽前先量：`cjk_metrics.py "文字" --size 14 --weight 600 --box 宽度`，左右各留 ≥ 12px。
- 一行放不下就换行（`<tspan>` 两行），或加宽盒子，不要压缩字号到 10px 以下。

### 4.3 几何

- 坐标落在 4px 网格；连线只用水平 / 垂直段（折线拐角），不要斜线箭头，除非该类型规范明确允许（如飞轮、雷达）。
- 箭头端点贴在盒子边上，离圆角 ≥ 12px；不得穿过无关节点，不得沿盒子边缘走线。
- 标签遮罩（与背景同色的小矩形）画在连线之后、节点之前不被覆盖。
- 内容不越出 viewBox。

### 4.4 变体

| 文件 | 要求 |
|---|---|
| `example-X.html` | 标准版：白底，单图 |
| `example-X-dark.html` | 深色版：使用 `*-dark` 色值，结构与标准版一致 |
| `example-X-full.html` | 讲解版：标准图 + 下方说明卡片（`.cards`）与页脚，解释这张图的设计取舍 |
| `example-X-animated.html` | 动效版：控制器脚本由构建自动同步，只需写 `<script data-diagram-controls></script>` 占位并遵守 animation.md 的标记契约 |

### 4.5 验收

```bash
python3 tools/build_skill.py
python3 skills/diagram-design-cn/scripts/check.py skills/diagram-design-cn/assets/example-X*.html
```

0 个错误才算完成。逐条确认警告，再渲染桌面和最窄目标尺寸。检查有用的标题与可见起点、中文断行、连线遮挡和图例对齐。

## 5. 复核与锁定

覆盖文件按某个上游版本翻译完成后运行：

```bash
python3 tools/build_skill.py --relock overlay/replace/references/type-X.md
```

上游这份文件以后再变，`build-report.json` 会把它列入 `stale_translations`，同步 PR 里附上上游 diff，按 diff 更新中文后重新 relock。
