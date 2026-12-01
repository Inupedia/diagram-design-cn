# ADR 0006：示例不内嵌字体

## 状态

已采纳

## 背景

全量示例内嵌 Noto 子集可达数十 MB，膨胀 git 与智能体上下文。画廊与交付物又需要离线正确字形。

## 决策

- `overlay` 与技能内 `example-*.html` **不**含 `/*fonts:begin` 块。
- 质量门对「含汉字未内嵌」仅警告。
- Pages 构建、e2e、export/MCP render 路径在临时副本或站点副本上调用 `embed_fonts.py`。

## 后果

- 克隆后直接打开示例可能回落系统字体；正式交付必须内嵌或走 export。
- 仓库体积与 diff 可读性显著改善。
