# 服务蓝图（Service Blueprint）

**最适合**：展示一项服务如何在少数阶段真实运行——客户做什么、能看见什么、什么留在幕后。**可见线（line of visibility）**是承重元素：客户与前台动作在其上，后台与支持在其下，共享同一阶段网格。读者需要看到：失败来自计费任务、队列还是风控，尽管客户行看起来只是简单重试。

**不是这一类：**

- 各阶段情绪、无后台 → **用户旅程**（`type-journey.md`）。旅程的承重元素是情绪曲线。说不出前台 / 后台分界，就不是蓝图。
- 跨明确负责方的交接流 → **泳道图**（`type-swimlane.md`）。那里箭头才是主张。蓝图是普查：阶段顺序即序列，等待时间是单元格文字。
- 带数据载荷的顺序节点 → **流程图**（`type-process.md`）。
- 单人的相位、等待、重试 → 状态机上的**生命周期相位图**（`semantic-patterns.md` §9）。
- 列式状态普查、无可见线 → **看板**（`type-kanban.md`）。列是*状态*，不是叙事阶段。
- 叙事主干 × 发布切片 → **故事地图**（`type-story-map.md`）。切割线是范围，不是可见性。
- 无阶段列的抽象带 → **分层栈**（`type-layers.md`）。

## 布局惯例

- **方向：** 阶段为等宽列（左 → 右叙事顺序），层为带标签行（上 → 下）。本版本无连接箭头——那是泳道领域。
- **viewBox：** 五层紧凑示例 `0 0 1280 512`（视层数与图例可取 512～720）。讲解版 SVG 相同，外加说明卡。
- **左边距：** 96px 放层标签。中文用 sans 10px · 500 · 自然字距（纯拉丁可用 `Geist Mono` 8px），水平，`text-anchor="end"` 于 x=88。**绝不** `writing-mode: vertical`。
- **阶段网格：** 4～6 列。本示例为 5 × 208px，沟槽 16px（`col_x = 96 + i·224`）。每个表头在列原点带 `data-stage`；该列每个单元格共用同一 `x`。
- **层顺序，上到下：**
  1. 实物证据（可选）— 48px
  2. 客户动作（必填）— 64px
  3. 交互线（发丝线）
  4. 前台动作 — 在场人员或可见产品（必填）— 64px
  5. **可见线（承重；比其它线更重）**
  6. 后台动作（必填）— 64px
  7. 内部交互线（发丝线）
  8. 支持流程（可选）— 48px
- **发丝线带：** 含描边共 8px。交互与内部交互为 1px `rule`（`data-role="interaction"` / `data-role="internal-interaction"`）。可见线为 2px `ink` @0.60（不低于 0.55，`data-role="visibility"`），须在纸上 ≥3:1——0.45 在浅色纸上不达标，别再变细。
- **单元格：** 每阶段每层一个动作。`Noto Sans SC` 12px，一行，列内居中。允许第二行 muted 10px 系统名或等待时长（如 `医保平台接口 · 等待 30 秒`）。必填层空单元格仅当 `data-name` 与印刷文字显式为 `—` 或 `Not applicable`（中文可用“不适用”）。
- **填充：** 客户与前台为 paper / 白底 + `ink` 描边。后台与支持用浅 `ink` 染色，让线以下读作隐藏工作，而非另一前台行。
- **焦点单元格（≤1，可选）：** 图要展示的失败、等待或交接——通常在可见线上下。accent 填充 `accent @ 0.08`（深色：`accent @ 0.10`），accent 描边，`data-focal="true"`。
- **图例：** 发丝线规则后横条，三键顺序 — 可见线、后台层、焦点单元格。

### 机器可读数据契约

每层组：`data-layer="evidence|customer|frontstage|backstage|support"`。

每格：`data-stage="<stage-id>"` 匹配表头 `data-stage`，加 `data-name` 为印刷动作。

可见线：`data-role="visibility"`。两条发丝线：`data-role="interaction"` 与 `data-role="internal-interaction"`。

可选焦点格：`data-focal="true"`，至多一格。

禁止 `transform`、移动几何的 `style` 或 `<style>`。

`scripts/verify-service-blueprint.py` 读取上述声明，绘制与声明不一致时构建失败。

### 服务蓝图元素范式

```svg
<!-- 阶段表头列原点 x=96；本列单元格复用该 x -->
<rect x="96" y="24" width="208" height="48" fill="none" data-stage="book"/>
<text x="200" y="62" fill="{ink}" font-size="13" font-weight="600"
      font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif" text-anchor="middle">预约挂号</text>

<g data-layer="customer">
  <rect x="768" y="136" width="208" height="64" rx="4" fill="{paper}" stroke="{ink @ 0.30}"
        stroke-width="1" data-stage="pay" data-name="重新点击支付"/>
  <text x="872" y="172" fill="{ink}" font-size="12"
        font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
        text-anchor="middle">重新点击支付</text>
</g>

<!-- 可见线：2px ink @0.60，介于前台底与后台顶 -->
<line x1="96" y1="276" x2="1200" y2="276" stroke="{ink @ 0.60}" stroke-width="2"
      data-role="visibility"/>

<g data-layer="backstage">
  <rect x="768" y="280" width="208" height="64" rx="4" fill="{accent @ 0.08}"
        stroke="{accent}" stroke-width="1.2" data-stage="pay"
        data-name="医保结算超时" data-focal="true"/>
  <text x="872" y="310" fill="{accent}" font-size="12" font-weight="600"
        font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
        text-anchor="middle">医保结算超时</text>
  <text x="872" y="328" fill="{muted}" font-size="10"
        font-family="'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
        text-anchor="middle">医保平台接口 · 等待 30 秒</text>
</g>
```

## 反模式

- **没有可见线**，或线坐在错误缝隙（不在前台与后台之间）。没有这条线就只是行表。
- **在蓝图上画情绪曲线。** 那是旅程；拆图。
- **箭头跨层。** 那是泳道。
- **每个失败格都 accent。** 至多一个焦点格；其余是普查。
- **必填层空白**且无 `—` /“不适用”标记。
- **超过 6 个阶段**；单元格超过两行文字。
- **层标签竖排。** 仅水平，在左边距。

## 诚实规则

- **网格是普查，不是流程图。** 阶段顺序即序列。等待与系统名是单元格文字，不是边。
- **必填层完整。** 每阶段有客户格、前台格、后台格。空位仍占列并写明。
- **可见线可核对。** 跨绘图区，坐在前台 / 后台缝，描边对 paper ≥3:1。
- **印刷文字与 `data-name` 一致。** 画“重试支付”却声明别的动作，就是两个故事。

规则可执行：`scripts/verify-service-blueprint.py` 读声明，对层序、可见性、网格、普查、焦点、预算、印刷标签、对比度或 CSS 移动标记失败。`scripts/test-verify-service-blueprint.py` 证明两极——交付示例通过，上述每类变异以具名发现失败。

## 示例

- [`assets/example-service-blueprint.html`](../assets/example-service-blueprint.html) — 标准浅色：智慧医院门诊挂号与诊间结算五个阶段，焦点落在“诊间缴费”后台的`医保结算超时`。
- [`assets/example-service-blueprint-dark.html`](../assets/example-service-blueprint-dark.html) — 标准深色，相同数据。
- [`assets/example-service-blueprint-full.html`](../assets/example-service-blueprint-full.html) — 讲解版：容器框 + 三张变宽说明卡 + 页脚。