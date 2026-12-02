# 流程图（Flowchart）

**最适合**：决策逻辑、算法、面向用户的分支流程（「要不要…？」）、新人引导路由、客服分流树、审批流。

要跟踪人员办事、单据交接、等待、核验和归档时，用[办事流程图](type-procedure-chart.md)。办事流程图里的菱形表示核验，流程图里的菱形表示判断。

## 布局约定
- 形状承载类型，不靠颜色：
  - **胶囊**（`rx=20`）——开始 / 结束
  - **矩形**（`rx=6`）——步骤 / 动作
  - **菱形**——判断（出口 ≤3）
  - **实心墨点**（`r=4`）——分支重新汇合处
- 流向上→下。菱形出口的上游惯例是「是」向右、「否」向下；中文示例采用「是」向下走主干、「否」向右走分支。两种都可以，全图统一即可——但无论哪种，**每条出线都必须带标签**。
- 焦点色（accent）用在快乐路径上，*或者*用在最关键的那一个判断上——绝不给每个判断都上。
- 两条线必须相交时，在其中一条上加小弧跳线，让交叉读得清。

## 反模式
- 用填充色表示节点类型（形状已经承担了这个信息）。
- 判断菱形有 4 个以上出口——拆成嵌套判断。
- 没有标签的判断分支。

## 示例
- [`assets/example-flowchart.html`](../assets/example-flowchart.html) — 标准浅色：线上告警处置（两级判断 + 主路径焦点终点）
- [`assets/example-flowchart-dark.html`](../assets/example-flowchart-dark.html) — 深色版
- [`assets/example-flowchart-full.html`](../assets/example-flowchart-full.html) — 讲解版

## 中文补充

- **全图实线**：流程图不用虚线——虚线语义（复核 / 退回）留给泳道图；流程图里的「打回」就是一条普通的实线分支。
- **跳线**：次要线加 8px 半圆跳线，画法见 [type-architecture.md](type-architecture.md)「交叉连线——跳线」。
- **菱形**：宽高比约 2:1（如 200×96）——3:1 以上的扁菱形文字会溢出尖角区，看着也不稳。菱形内文字 ≤6 个汉字（只有中部够宽）；放不下就拆成两个判断。
- **分支标签**：「是 / 否 / 通过 / 打回」用 sans 10–12px / 500，压在 `paper` 遮罩上。中文示例让标签**骑在线上**：遮罩断口中心对准线段中点（水平线 y 居中、竖直线 x 居中），沿线方向留约 4px 净空——竖线上的标签遮罩取 18px 高，别让切断的线头贴字，也别把下段线吃没。
- **布局**：主干居中一列，分支向右展开，终点胶囊在右侧对齐成一列。节点 ≤9。
- **字号**：步骤名 sans 12px / 600；子标签里的技术串或短语用 mono 10px；中文标签一律 ≥10px。
- 不在菱形里塞长句。

## 验收与质量门

交付前对该类型的示例 HTML 跑统一质量门（几何、字体、对比度、动效契约等）：

```bash
python3 skills/diagram-design-cn/scripts/check.py assets/example-flowchart.html
```

含汉字的成品在分发前内嵌随包字体，避免远程字体：

```bash
python3 skills/diagram-design-cn/scripts/embed_fonts.py 图.html
```

需要栅格化核对排版时导出 PNG（默认静态最终态）：

```bash
python3 skills/diagram-design-cn/scripts/export.py 图.html --format png --no-check -o /tmp/preview.png
```

定框宽前用 CJK 度量工具量中文标签（含汉字 ≥10px；节点名建议 12–14px / 600）：

```bash
python3 skills/diagram-design-cn/scripts/cjk_metrics.py "标签文字" --size 12 --weight 600 --box 160
```

色值只取 `styles/default.json` 的语义角色（`paper`、`ink`、`muted`、`accent` 等）及其 α 梯子，不手抄上游默认皮肤的十六进制。连线遵守正交与端口规则；标签用与背景同色的 paper 遮罩骑线，避免被箭头穿过。

## 复杂度预算

- 节点 ≤9（含开始 / 结束胶囊与汇合墨点）。判断菱形出口 ≤3；需要更多出口时嵌套判断。
- 至多一条快乐路径 accent 着色，或一个最关键判断 accent——不要两者都铺满。
- 全图只用实线箭头；复核 / 退回语义留给泳道或状态机里的虚线。

## 与视觉回归

动效版流程图须遵守 [animation.md](animation.md)；静态交付仍以标准版 HTML 为验收基准。
