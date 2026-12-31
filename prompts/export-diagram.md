---
description: 将 diagram-design-cn 图表 HTML 导出为 SVG、PNG 及可选矢量 PDF
argument-hint: "<html-file> [--svg-only|--png-only|--pdf-only] [--pdf] [--page-size=a4|a3|letter] [--full-page] [--scale=N] [--output=<path>] [--registry]"
---

从 Pi 公布的 `SKILL.md` 路径定位 `diagram-design-cn` 技能目录（不要假设技能位于当前工作目录下），读取 `SKILL.md` 与相邻的 `references/export.md`，以该参考为唯一权威依据，调用技能目录内的 `scripts/export.py` 将 `$1` 导出为请求格式。若带 `--registry`，另读 `references/export-registry.md` 写出块元数据文件——与图像导出是独立流程。

完整参数字符串：`$ARGUMENTS`

## 默认行为

- 无格式标志（或仅有 `--scale` / `--output`）且无 `--registry`：在源文件旁同时生成 `.svg` 与 `.png`（PNG 默认 `scale=2`）。`--svg-only`、`--png-only`、`--pdf-only` 限制为单一格式；`--pdf` 在默认或所选格式之外加出矢量 `.pdf`。
- 仅传 `--registry` 且无任何图像/PDF 标志时，只输出 `<basename>.registry.json`，不生成 SVG/PNG/PDF，也不需要 Playwright；若需同时出图，须显式加上格式标志。

## 参数说明

- `--svg-only` / `--png-only` / `--pdf-only` / `--pdf`
- `--page-size=a4|a3|letter` — PDF 适配横向纸幅；`--full-page` — PDF 保留讲解版外层
- `--scale=N` — PNG 设备缩放倍数 `1`～`4`（支持小数，默认 `2`）
- `--output=<path>` — 输出基路径；`--registry` — 输出 `data-block-*` 元数据 JSON

## 必须行为

1. 未给源路径 → 询问要导出哪个 `.html`，不要猜测。
2. 源为 `assets/index.html` 或不含 `<svg>` → 拒绝并说明，不写任何文件。
3. 请求 PNG/PDF 但未安装 Playwright → 原样给出参考中的安装说明并停止，**不要**自动安装。
4. `--scale` 非有限数字或不在 `1`～`4`（含），或 `--svg-only` / `--png-only` / `--pdf-only` 同时传了多个 → 拒绝。
5. 带 `--registry` 但源文件无 `data-block-id` → 拒绝，不写空文件。

导出完成后汇报输出路径、文件大小以及 stderr 上打印的任何警告。
