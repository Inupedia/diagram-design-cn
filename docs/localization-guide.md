# 本地化规范

本文是 overlay/ 中文覆盖层的写作与验收标准。新增或更新任何中文文件前先读一遍。

## 1. 放在哪里

| 情况 | 位置 | 说明 |
|---|---|---|
| 上游有同路径文件，中文整体替换 | `overlay/replace/<技能内路径>` | 写完运行 `python3 tools/build_skill.py --relock <路径>`，记录所对应的上游版本 |
| 中文版独有文件 | `overlay/add/<技能内路径>` | 上游日后出现同名文件时构建会报冲突 |
| 上游脚本必须改动 | `overlay/patches/*.patch` | 只改几行；逻辑写进 `overlay/add/scripts/cn_hooks.py` |
| 不随技能分发的上游文件 | `overlay/drop.json` | 写明原因 |

`upstream/` 与 `skills/diagram-design-cn/` 都不手改：前者由 `tools/sync_upstream.py` 写入，后者由 `tools/build_skill.py` 生成。

## 2. 参考文档（references/*.md、SKILL.md）

- **结构跟随上游**：章节顺序、标题层级、表格行与上游一致，便于上游日后改动时逐段对照。可以在末尾追加「中文补充」小节，但不要打散上游结构。
- **代码与标识符不翻译**：`data-*` 属性、CSS 类名、坐标、十六进制色值、脚本参数、文件名保持原样。代码块中的 SVG 示例里，人类可读文字改成中文，字体栈改成中文栈（见第 4 节）。
- **色值以角色称呼**：写「accent（焦点色）」「ink」「muted」，具体值引用 `styles/default.json`，不复制上游默认皮肤的十六进制值（上游 `#bf4520` 等在中文版不是默认值）。
- **工具名对齐中文版运行时**：
  - 质量门：`python3 <技能目录>/scripts/check.py 图.html`（内部跑上游 `self_check.py --offline`、`verify_geometry.py` 和中文 `zh_check.py`）
  - 字体内嵌：`python3 <技能目录>/scripts/embed_fonts.py 图.html [--font 字体文件]`
  - 导出：`python3 <技能目录>/scripts/export.py 图.html --format svg|png|pdf`
  - 文字宽度：`python3 <技能目录>/scripts/cjk_metrics.py "文字" --size 14 --weight 600 --box 160`
  - 屏幕阅读检查：`reading_check.py`；数据与导入保真：`content_check.py`
  - 导入：`mermaid_extract.py`、`drawio_extract.py`、`plantuml_extract.py`、`excalidraw_extract.py`
  - MCP：`mcp_server.py`（`check` / `render` / `export`）
- **不出现 Google Fonts、Geist（无衬线）、Instrument Serif** 作为推荐字体；中文版字体策略见第 4 节。上游讲韩文、繁体的宽度规则可以保留为「其他文字」说明。
- **语气**：直接、可执行，用「做 / 不做」，不写营销腔；术语首次出现时括注英文，如「泳道图（Swimlane）」。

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

- 含汉字的文字 ≥ 10px；节点名 12–14px / 600，次级说明 10–11px。
- 中英文、中文与数字之间加空格：「Kafka 集群」「第 3 周」。标点用全角：，。：；（）「」。
- 中文眉题 letter-spacing 0.3em、不大写；拉丁眉题才用大写和 0.18em。
- 定框宽前先量：`cjk_metrics.py "文字" --size 12 --weight 600 --box 宽度`，左右各留 ≥ 12px。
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

0 个错误才算完成；警告逐条确认，确属合理才保留。最后用浏览器渲染看一眼：文字是否溢出、箭头是否被遮、图例是否对齐。

## 5. 复核与锁定

覆盖文件按某个上游版本翻译完成后运行：

```bash
python3 tools/build_skill.py --relock overlay/replace/references/type-X.md
```

上游这份文件以后再变，`build-report.json` 会把它列入 `stale_translations`，同步 PR 里附上上游 diff，按 diff 更新中文后重新 relock。
