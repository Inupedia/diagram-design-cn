---
description: 按指定格式、尺寸与细节层级，将 draw.io 文件重绘为现代中文图表
argument-hint: <drawio-file> [--format=html|svg|png|html+png] [--size=<preset>] [--detail=faithful|balanced|simplified] [--audience=engineer|mixed|executive] [--type=<diagram-type>] [--page=N|NAME|all] [--variant=light|dark|full] [--output=<path>]
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
---

将当前工作区自有的本地 draw.io 文件 `$1` 离线重绘为本技能设计体系下的中文图表（不拉取外部网址或第三方文档），以 [`skills/diagram-design-cn/references/import-drawio.md`](../skills/diagram-design-cn/references/import-drawio.md) 与 [`skills/diagram-design-cn/references/output-spec.md`](../skills/diagram-design-cn/references/output-spec.md) 为唯一权威依据，不要在此重复实现。

完整参数字符串：`$ARGUMENTS`

支持 `.drawio`、`.drawio.xml`、`.xml`、`.drawio.png` 与 `.drawio.svg`。

## 默认值

- `--format=html` — 在源文件旁输出单文件自包含 HTML。
- `--size=doc-inline` — 默认文档画幅。
- `--detail=balanced` · `--audience=mixed`。
- `--variant=light` — 简洁浅色模板。
- 单页文件直接取唯一页面；多页文件先列出各页并询问绘制哪一页。
- 图表类型根据提取结构自动选定；`--type` 可强制指定 [`SKILL.md` §3](../skills/diagram-design-cn/SKILL.md) 中的任一视觉类型。

## 参数说明

- `--format` — `html`（默认）、`svg`、`png` 或 `html+png`。非 HTML 格式均先生成 HTML，再经 `scripts/export.py`（见 `references/export.md`）导出，禁止手写导出文件。
- `--size` — `output-spec.md` 中的任一尺寸预设：`doc-inline`、`doc-wide`、`slide-16x9`、`slide-4x3`、`social-og`、`social-square`、`print-a4-landscape`、`print-a3-landscape`、`print-letter-landscape`、`fit`。
- `--detail` — `faithful`（≤24 节点，分区）、`balanced`（≤9）、`simplified`（≤7）。
- `--audience` — `engineer`、`mixed`、`executive`（决定措辞，不决定节点数）。
- `--type` — 强制指定图表类型，跳过自动推断。
- `--page` — 页索引、页名称或 `all`（每页各出一个文件）。
- `--variant` — `light`（浅色）、`dark`（深色）或 `full`（讲解版）。
- `--output` — 输出基路径，按格式自动追加扩展名。

## 必须行为

1. **未提供文件路径** → 询问要重绘哪个 `.drawio` 文件，不要猜测。
2. **先定位已安装技能目录并运行 `<技能目录>/scripts/drawio_extract.py`**。不要假设技能在当前工作目录下，也不要直接当文本读 `.drawio`（多数文件经过压缩，原始 XML 全是几何噪声）。
3. **提取脚本非零退出** → 原样转述报错信息并停止。
4. **摘要显示 0 个节点** → 源文件是纯位图或已加密，如实告知并请用户提供原始可编辑文件，不凭空编造内容。
5. **多页文件且未传 `--page`** → 列出各页名称及节点/边数量，询问用户选哪一页。
6. **所选细节层级在目标尺寸下放不下**（如 40 节点源图要求 `slide-16x9` + `faithful`）→ 动笔前先说明，建议改为“总览 + 分区详图”。
7. **`--detail=faithful` 超过 9 个节点** → 按分区组织布局；超过 24 个节点拆分为总览与详图。
8. **绝不沿用源图的坐标、颜色或字体**——按当前生效样式与中文视觉规范重新排版，成稿运行 `check.py` 与 `embed_fonts.py`。
9. 写入并验收通过后，汇报输出路径、文件大小、四个输出旋钮取值以及**保真台账**（合并、折叠或省略了哪些内容）。
