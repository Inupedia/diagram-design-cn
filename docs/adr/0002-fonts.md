# ADR 0002：中文字体策略

## 状态

已采纳

## 背景

上游默认 Google Fonts（Geist / Instrument Serif）。中文环境需要离线、无远程依赖，且汉字宽度与拉丁差异大。中文参考版曾用 MiSans / Sarasa，许可与等宽栈回落不理想。

## 决策

- 随包分发：Noto Sans SC 400/500/600、Noto Serif SC 400/600（GB2312 子集）、Geist Mono 400/500/600（拉丁等宽，OFL）。
- 栈首：`Noto Sans SC` / `Noto Serif SC` / `Geist Mono`（汉字回落 Noto Sans SC）。
- 技能示例**不**内嵌字体（控制体积与上下文）；画廊站点与代理交付物用 `embed_fonts.py` 按用字子集化后内嵌。
- 导出入口在临时副本自动内嵌后再转 SVG/PNG/PDF。

## 后果

- 示例打开依赖本机 CJK 字体或先内嵌；质量门对「含汉字未内嵌」给警告不给错误。
- 等宽技术串不再误用比例字体。
