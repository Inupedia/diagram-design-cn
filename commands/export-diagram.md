---
description: 将 diagram-design-cn 图表 HTML 导出为同目录的 .svg、.png 及可选 .pdf
argument-hint: <html-file> [--svg-only|--png-only|--pdf-only] [--pdf] [--page-size=a4|a3|letter] [--full-page] [--scale=N] [--output=<path>] [--registry]
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
---

将 `$1` 处的图表 HTML 导出为 `.svg`、`.png` 和 / 或 `.pdf`，流程以 [`skills/diagram-design-cn/references/export.md`](../skills/diagram-design-cn/references/export.md) 为唯一权威依据，不要在此重复实现。按请求格式运行已安装技能包内的统一入口 `scripts/export.py`。若带 `--registry`，另按 [`skills/diagram-design-cn/references/export-registry.md`](../skills/diagram-design-cn/references/export-registry.md) 写出块元数据文件——与图像导出是独立流程。

完整参数字符串：`$ARGUMENTS`

## 默认行为

- **无格式标志（或仅有 `--scale` / `--output`）且无 `--registry`**：在源文件旁同时生成 `.svg` 与 `.png`（如 `diagram.html` → `diagram.svg` + `diagram.png`）。`--svg-only`、`--png-only` 或 `--pdf-only` 将输出限制为单一格式；加 `--pdf` 可在默认或所选格式之外再输出 `.pdf`。
- PNG 默认以 `device_scale_factor=2` 渲染。
- **仅给 `--registry`、且未同时给 `--svg-only` / `--png-only` / `--pdf` / `--pdf-only` 时，只产出 registry JSON**——上述 SVG/PNG 默认不适用，也不需要 Playwright。若要同时出图或 PDF，须显式加上对应格式标志。

## 参数说明

- `--svg-only` — 只输出 SVG，不启动 Playwright。
- `--png-only` — 只输出 PNG。
- `--pdf` — 另通过 `export.py` 输出可打印矢量 `.pdf`（默认精确 viewBox 边界），需要 Playwright。
- `--pdf-only` — 只输出矢量 PDF，需要 Playwright。
- `--page-size=a4|a3|letter` — PDF 适配横向 A4、A3 或 US Letter 纸幅，而非精确 viewBox。
- `--full-page` — PDF 保留讲解版外层（页眉、卡片、页脚），而非仅导出 `<svg>` 图区。
- `--scale=N` — 覆盖 PNG 设备缩放倍数，取值 `1`～`4`（支持 `1.25` 等小数），默认 `2`。
- `--output=<path>` — 覆盖输出基路径，按格式自动追加扩展名。
- `--registry` — 输出 `<basename>.registry.json`（各块的 `data-block-*` 元数据），不需要 Playwright。

## 必须行为

1. **未提供源路径** → 询问要导出哪个 `.html`，不要猜测。
2. **源为 `assets/index.html`（画廊页、单文件多 SVG）** → 拒绝，要求指定具体图表文件（见 `export.md` 边界情况）。
3. **源文件不含 `<svg>`** → 拒绝并说明，不写入任何文件。
4. **请求 PNG/PDF 但未安装 Playwright** → 原样给出参考中的安装说明并停止，**不要**自动安装。
5. **`--scale` 非数字、非有限或不在 `1`～`4`（含）** → 拒绝；区间内小数合法。
6. **`--svg-only`、`--png-only`、`--pdf-only` 同时传入多于一个** → 拒绝（互斥）。
7. **带 `--registry` 但源文件无 `data-block-id`** → 拒绝，不写空或残缺 registry（见 `export-registry.md`）。
8. **仅传 `--registry`（无任何图像/PDF 标志）** → 只写 registry JSON，不生成 SVG/PNG/PDF，也不检查 Playwright。

完成后向用户报告输出路径、文件大小以及 stderr 上打印的任何警告。
