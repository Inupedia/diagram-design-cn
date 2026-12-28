# 时间线（Timeline）

**最适合**：发布历史、项目里程碑、事故时间线、路线图、changelog 可视化。按比例展示线性资产沿线站点、跨度与显式轴折断时，使用[线路条带图（Route strip）](semantic-patterns.md#11-线路条带图route-strip)。

## 布局惯例

- 水平发丝基线横贯中部（`stroke-width=1`）。中文版建议 **muted @ 0.50**（比墨色轻一级），**贯通画布 0→1000**：左缘与标题线对齐，轴两端加端点短刻度。
- 时间边界（季度、月份、冲刺）处打刻度，日期标签在下方，走 `arrow-label` 角色：纯数字日期（`2026-03`）用黑体数字 9px（不用等宽字体）；含汉字（`3 月`）用 sans 12px。
- 事件 = 基线上的实心小圆点（`r=4`）。标签上下交替避免碰撞，用 1px 发丝垂线连到圆点。
- 重大里程碑：accent 圆点（`r=6`）+ 加粗的 `node-name` 角色标签。中文版做**焦点色全套**——垂杆、圆点、日期字、标题全部 accent；标题 600 保持常规字号 12px，靠颜色区分，不放大字号、不加光晕圈。
- **时间比例必须诚实**：间隔不相等，圆点间距就不相等（节点 x 按真实时刻线性映射到轴段）。不为美观伪造等距。某段过密就把轴明显断开。

### 中文排版补充

- **跨年只打刻度，不加年份水印**：年份交界处打一道刻度 + soft 色日期标签（`2026-01`，黑体数字 9px），眉题写清起止年份（`2025—2026`）。不要在轴下铺 72px 大号背景年份——那是西式杂志装饰，国内读者读来是噪声（见 [chinese-visual-design.md §4.1](chinese-visual-design.md)）。单年之内的季度 / 月份边界只用普通小刻度。
- 事件标签：含汉字 sans 12px；日期与名称分两行（上侧事件自轴向外 = 名称 → 日期；下侧事件 = 日期 → 名称）。
- **上下两侧标签都不溢出画布**：上方事件从 y=12 起排，杆线从标签底连到轴；下方事件同理收在画布内。
- 图例横条：图例线右缘贯通；锚 = 最下内容元素底 + 56（示例里最下内容是下侧事件名基线 y=200，图例线落在 y=256）；口径注右锚 x=1000（`text-anchor="end"`）。

## 时间或距离的度量轴

- **单位**——在坐标轴或根 `<svg>` 上声明一次 `data-unit`，在轴末端印出一次单位（如 `m`），刻度数字本身只印裸数（中文版用无衬线黑体数字，不用等宽字体）。
- **跨度长度**——当区间跨度本身承载信息时，用高 16px、宽 `Δvalue × scale` 的实心条带替代单根发丝线（交替段填充取 `style-guide.md` α 梯子标准档，如 `ink @ 0.15` 与 `ink @ 0.30`）。
- **4px 网格舍入契约**——先从统一起点计算真实比例位置，再贴到 4px 网格；任意两个贴格点之间的像素距离与理论缩放距离偏差不超过 1 个网格步长（4px），并在根上声明 `data-grid-tolerance="4"`。
- **轴折断画法**——先扣除被省略的区间再按比例缩放；在条带与坐标轴上叠加 8px 宽的纸色缺口与两条斜杠，并用醒目的 `accent`（焦点蓝）印出被省略的单一数值。在线路条带图中声明 `data-axis-break`、`data-from-m`、`data-to-m` 与 `data-cx`，所有站点与事件均须避开省略区间与斜杠。
- **复杂度预算**——遵循 [layout-budget.md](layout-budget.md) 中的时间线行（≤9 事件/站点、≤8 跨度、≤6 引出点/子事件、≤2 折断、≤1 焦点）；标记类型超过两种时附底部图例，超预算时拆分为总览条带与分段详图。

## 反模式

- 时间上不等距的事件画成等距。
- 缺轴标签（“这单位是什么？”）。
- 标签挤作一团不加垂直错层——不可读。
- 每个事件都是焦点色里程碑（重大 = 少数）。
- 汉字日期标签 < 10px。

## 示例

- [`assets/example-timeline.html`](../assets/example-timeline.html) — 标准版：App 2.0 从立项到全量发布历时 13 个月，跨年刻度 + 焦点色重大节点全套 + 间距等比
- [`assets/example-timeline-dark.html`](../assets/example-timeline-dark.html) — 深色版（对称换基，α 不动）
- [`assets/example-timeline-full.html`](../assets/example-timeline-full.html) — 讲解版（副题 + 三张说明卡 + 页脚）
- [`assets/example-timeline-route-strip.html`](../assets/example-timeline-route-strip.html) — 线路条带图（标准浅色）：园区北环主干光缆 2,989 米按比例排布 7 站点、6 跨度与 1,587 米轴折断
- [`assets/example-timeline-route-strip-dark.html`](../assets/example-timeline-route-strip-dark.html) — 线路条带图（深色版）
- [`assets/example-timeline-route-strip-full.html`](../assets/example-timeline-route-strip-full.html) — 线路条带图（讲解版）

## 验收与质量门

交付前对该类型的示例 HTML 跑统一质量门（几何、字体、对比度、动效契约等）：

```bash
python3 skills/diagram-design-cn/scripts/check.py assets/example-timeline.html
```

含汉字的成品在分发前内嵌随包字体，避免远程字体：

```bash
python3 skills/diagram-design-cn/scripts/embed_fonts.py 图.html
```

需要栅格化核对排版时导出 PNG（默认静态最终态）：

```bash
python3 skills/diagram-design-cn/scripts/export.py 图.html --format png --no-check -o /tmp/preview.png
```

定框宽前用 CJK 度量工具量中文标签（含汉字 ≥10px；节点名建议 12～14px / 600）：

```bash
python3 skills/diagram-design-cn/scripts/cjk_metrics.py "标签文字" --size 12 --weight 600 --box 160
```

色值只取 `styles/default.json` 的语义角色（`paper`、`ink`、`muted`、`accent` 等）及其 α 梯子，不手抄上游默认皮肤的十六进制。连线遵守正交与端口规则；标签放在与背景同色的 paper 遮罩上并与连线保持 6～10px 净空，避免压线或被箭头穿过。

## 与甘特、步骤轨的区分

时间点叙事用时间线；带依赖与工期的调度块用甘特；无日历坐标的顺序阶段轨用 steps。不要在时间线上画伪甘特条。

## 复杂度预算

里程碑 ≤8，时间轴分段清晰；事件过多时按年代或主题拆图。
