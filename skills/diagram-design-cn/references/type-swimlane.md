# 泳道图（Swimlane）

**最适合**：跨职能流程、RACI 式职责流、供应商交接、多团队协作的发布流程。

**不是这一类**：要在同一张阶段网格上展示“客户看得见的”与“藏在后台的”→ 用**服务蓝图（Service blueprint）**（`type-service-blueprint.md`）。蓝图没有箭头，阶段顺序本身就是先后。

要跟踪每份单据在哪一步创建、等待、核验或归档时，用[办事流程图](type-procedure-chart.md)。

## 布局惯例

- 横向泳道（或纵向列）——每个角色 / 团队一道。道标签放左缘（或顶部）：中文用 sans 12px · 600、自然字距（`0`），纯拉丁角色名用 `eyebrow-tech`。左侧留一条**角色列**（发丝竖线隔开）放道标签。
- 道分隔线：1px 发丝线 `ink @ 0.10`，相邻道用 `paper` 与 `ink @ 0.02` 轻柔交替。
- 流程步骤 = 圆角矩形（`rx=8`），放在**执行该步骤的角色道内**；箭头表达流转。
- 连线遵守通用几何：道内流转 = 水平直线；跨道交接 = 正交折线（先竖后横或先横后竖），端点离圆角 ≥ 12px；复核 / 退回类用虚线（`4,3`）；关键交接用 accent 1.5px。质量门（`scripts/check.py` 内的 `verify_geometry.py`）会把斜线箭头报为错误。
- 箭头小签：paper 色矩形遮罩 + 中文 sans 10～11px · 500 自然字距短语（“交接”“复核”“下单触发”），置于连线旁侧并留足 6～8px 净空不压断线身，关键交接用 `accent`。
- **交接（跨道箭头）是最重要的边**——考虑把 accent（焦点色）落在引入最多耦合或等待的那次交接上。
- 不强求每道步骤数相等；一道只有一个步骤是正常的。

## 长泳道：重复背景道名（长图滚动与投屏）

当道头滚出视口后，读者很容易分不清当前步骤归谁负责。只要泳道沿主轴方向长度超过 **500 viewBox 单位**（约一屏以上），就在道内重复浅灰背景道名：

- **重复间距**：纵向泳道（列）沿纵向每隔 **400 viewBox 单位**向下重复（在默认 1200px 容器下约 480px，保证任意一屏至少可见一处道名）；横向泳道每隔 **600 单位**向右重复（从左侧标签栏之后起算）。首个重复位于道头下方一个间隔处；距泳道末端不足 200 单位时省略最后一次。
- **中文排版样式**：中文道名使用无衬线黑体 16px / 500、**自然字距（`0`–`0.04em`，绝不拉宽成 `0.18em` 标语字距）**，填充 `muted @ 0.30`（浅色 `rgba(78,89,105,0.30)`，深色 `rgba(169,174,184,0.30)`）；仅纯拉丁角色名可用 `eyebrow-tech` 大写。既退在背景里不抢戏，又能在投屏远看时一眼辨认。
- **对齐位置**：位于泳道内侧、距该道左边缘 12 单位左对齐，避开步骤卡片的中轴线。
- **绘制层序与避让**：画在道分隔线**之后**、连线与步骤盒**之前**，确保步骤和连线永远压在上方。背景道名绝不与任何步骤盒、连线或箭头标签重叠；若原定位置碰撞，沿泳道滑动至多 100 单位到最近的净空处，无净空则直接跳过该处重复。
- **无障碍**：重复道名纯属视觉辅助装饰，统一包裹在 `<g aria-hidden="true">` 中；真正的道头保持完整对比度，作为屏幕阅读器读取的唯一角色标签。
- **短图不加**：所有泳道长度均 ≤ 500 单位时，不添加任何重复背景标签。

## 反模式

- 没有标签的道。
- 一个步骤跨在两条道上（必须指定唯一负责方）。
- 箭头来回蛇形——重排步骤让主流程大体直线推进。
- 交接箭头无标签（交接点通常需要说明交付物或条件）。
- 用颜色区分步骤归属——道已经表达了归属，颜色只留给焦点。
- 背景重复道名使用高对比实色，或压在步骤盒与连线上——它是背景参考，不是前景内容。
- 在 ≤ 500 单位的短泳道里重复道名，徒增视觉噪声。

## 示例

- [`assets/example-swimlane.html`](../assets/example-swimlane.html) — 标准版：采购审批流，四道角色 + 焦点色交接
- [`assets/example-swimlane-long.html`](../assets/example-swimlane-long.html) — 纵向长泳道版：从采购立项比价到三单匹配付款，带避让步骤与连线的重复背景道名
- [`assets/example-swimlane-dark.html`](../assets/example-swimlane-dark.html) — 深色版（对称换基，α 不动，焦点提档 0.10）
- [`assets/example-swimlane-full.html`](../assets/example-swimlane-full.html) — 讲解版（副题 + 三张说明卡 + 页脚）

## 验收与质量门

交付前对该类型的示例 HTML 跑统一质量门（几何、字体、对比度、动效契约等）：

```bash
python3 skills/diagram-design-cn/scripts/check.py assets/example-swimlane.html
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

## 与服务蓝图、流程图的区分

泳道主张**箭头与交接**；服务蓝图主张**可见线上下普查**且无箭头；参数化 IN/OUT 芯片与工具列在**流程**（`type-process.md`）。客户情绪曲线在**用户旅程**。

## 复杂度预算

道 ≤6，每道步骤以能直线推进为准；来回蛇形说明应重排或拆图。

## 元素范式（单步）

```svg
<rect x="{x}" y="{y}" width="120" height="48" rx="6" fill="{paper}" stroke="{ink}" stroke-width="1"/>
<text x="{x+60}" y="{y+28}" fill="{ink}" font-size="12" font-weight="600"
      font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif" text-anchor="middle">步骤名</text>
```

步骤盒先于箭头声明，让连线压在矩形之下；跨道折线用 `r=8` 肘弯，交接标签压在 paper 遮罩上。
