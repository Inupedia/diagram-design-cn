<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="diagram-design-cn：面向编码智能体的中文图表技能">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1d4ed8.svg" alt="MIT License"></a>
  <a href="#成品画廊"><img src="https://img.shields.io/badge/types-56-0f766e.svg" alt="56 diagram types"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-2.6.192--cn.1-1c2436.svg" alt="version 2.6.192-cn.1"></a>
  <a href="https://inupedia.github.io/diagram-design-cn/"><img src="https://img.shields.io/badge/gallery-online-1d4ed8.svg" alt="online gallery"></a>
  <a href="https://github.com/Inupedia/diagram-design-cn/actions/workflows/ci.yml?query=branch%3Amain"><img src="https://github.com/Inupedia/diagram-design-cn/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
</p>

用中文描述系统、流程或数据，编码智能体按规范产出**单文件 HTML 图表**（内联 SVG）：中文排版、字体内嵌、断网可开。覆盖架构、流程、时序、状态、ER / schema、旅程、甘特、Wardley、柱线散点等 **56** 种类型；每种含标准 / 深色 / 讲解三档。

```bash
npx skills add https://github.com/Inupedia/diagram-design-cn --skill diagram-design-cn
```

然后直接让智能体画图，例如：「画一张我们应用的生产架构图」。

<p align="center">
  <a href="https://inupedia.github.io/diagram-design-cn/"><strong>打开在线画廊 →</strong></a>
</p>

---

<p align="center">
  <img src="./assets/readme/section-gallery.svg" width="100%" alt="成品画廊">
</p>

精选浅色标准档导出（点图进入[在线画廊](https://inupedia.github.io/diagram-design-cn/)对应条目）。完整 56 张见下方折叠区，包括本次新增的数据包结构图和办事流程图。

<table>
  <tr>
    <td width="33%"><a href="https://inupedia.github.io/diagram-design-cn/#architecture"><img src="screenshots/architecture.png" alt="AI 客服平台 · 生产架构" width="100%"></a></td>
    <td width="33%"><a href="https://inupedia.github.io/diagram-design-cn/#flowchart"><img src="screenshots/flowchart.png" alt="线上告警怎么处置？" width="100%"></a></td>
    <td width="33%"><a href="https://inupedia.github.io/diagram-design-cn/#sequence"><img src="screenshots/sequence.png" alt="扫码点单链路 · 从提单到取餐码" width="100%"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#mindmap"><img src="screenshots/mindmap.png" alt="短视频账号运营" width="100%"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#bar"><img src="screenshots/bar.png" alt="2026 H1 各渠道新增用户" width="100%"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#exploded"><img src="screenshots/exploded.png" alt="应用三层结构：一个产品的拆解" width="100%"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#state"><img src="screenshots/state.png" alt="文章生命周期 · 从草稿到归档" width="100%"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#journey"><img src="screenshots/journey.png" alt="协作工具试用转付费 · 第一周" width="100%"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#high-level"><img src="screenshots/high-level.png" alt="K8s 数据栈全景" width="100%"></a></td>
  </tr>
</table>

<details>
<summary><strong>展开全部 56 种类型缩略图</strong></summary>

<br>

<table>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#architecture"><img src="screenshots/architecture.png" alt="AI 客服平台 · 生产架构" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#architecture-delta"><img src="screenshots/architecture-delta.png" alt="订单履约：改造前与改造后" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#deployment"><img src="screenshots/deployment.png" alt="结算服务 · 生产部署" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#flowchart"><img src="screenshots/flowchart.png" alt="线上告警怎么处置？" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#sequence"><img src="screenshots/sequence.png" alt="扫码点单链路 · 从提单到取餐码" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#state"><img src="screenshots/state.png" alt="文章生命周期 · 从草稿到归档" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#event-modeling"><img src="screenshots/event-modeling.png" alt="电影票选座下单：从命令到读模型" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#er"><img src="screenshots/er.png" alt="内容平台 · 数据模型" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#db-schema"><img src="screenshots/db-schema.png" alt="电商数据库 · 订单子系统" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#requirement-traceability"><img src="screenshots/requirement-traceability.png" alt="支付合规需求：从条款到证据" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#uml-class"><img src="screenshots/uml-class.png" alt="支付域 · 类图" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#data-flow"><img src="screenshots/data-flow.png" alt="数据平台 · 谁在哪个阶段碰数据" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#process"><img src="screenshots/process.png" alt="季度入户调查 · 从问卷设计到公开发布" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#swimlane"><img src="screenshots/swimlane.png" alt="采购审批流 · 谁在什么时候接手" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#service-blueprint"><img src="screenshots/service-blueprint.png" alt="线上挂号就诊——患者看不见的那一半" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#org-chart"><img src="screenshots/org-chart.png" alt="研发部责任图 · 谁拥有什么" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#tree"><img src="screenshots/tree.png" alt="订单系统模块分解" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#mindmap"><img src="screenshots/mindmap.png" alt="短视频账号运营" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#dependency"><img src="screenshots/dependency.png" alt="TypeScript 单仓 · 依赖结构" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#git-graph"><img src="screenshots/git-graph.png" alt="2.4 版本发版分支：功能合入、切发布、热修复回流" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#wardley"><img src="screenshots/wardley.png" alt="AI 助手产品 · Wardley 地图" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#nested"><img src="screenshots/nested.png" alt="数据访问边界" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#layers"><img src="screenshots/layers.png" alt="AI 应用技术栈 · 差异化到底发生在哪一层" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#fishbone"><img src="screenshots/fishbone.png" alt="查询 p99 延迟事故 · 根因分析" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#sbgn"><img src="screenshots/sbgn.png" alt="己糖激酶迈出糖酵解第一步" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#kanban"><img src="screenshots/kanban.png" alt="数据平台迭代看板 · 2026 W36" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#timeline"><img src="screenshots/timeline.png" alt="App 2.0 · 2025–2026 五个关键节点" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#steps"><img src="screenshots/steps.png" alt="个人所得税年度汇算：五步办完" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#journey"><img src="screenshots/journey.png" alt="协作工具试用转付费 · 第一周" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#story-map"><img src="screenshots/story-map.png" alt="报表工具 · 首个发布" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#gantt"><img src="screenshots/gantt.png" alt="App 2.0 重构 · 十二周排期" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#schedule-network"><img src="screenshots/schedule-network.png" alt="服务端接口有 2 天时差，其余四道工序决定 11 天工期" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#quadrant"><img src="screenshots/quadrant.png" alt="团队 AI 自动化机会 · 2026 H2" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#loop"><img src="screenshots/loop.png" alt="开发者工具的增长飞轮" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#pyramid"><img src="screenshots/pyramid.png" alt="用户参与金字塔 · 少数人创造多数价值" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#venn"><img src="screenshots/venn.png" alt="数据团队成员画像" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#bar"><img src="screenshots/bar.png" alt="2026 H1 各渠道新增用户" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#waterfall"><img src="screenshots/waterfall.png" alt="云成本预算桥 · 2025 → 2026" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#line"><img src="screenshots/line.png" alt="近 12 周活跃用户趋势" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#scatter"><img src="screenshots/scatter.png" alt="广告计划：展示量 × 转化率" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#dumbbell"><img src="screenshots/dumbbell.png" alt="改版后，哪些自助流程更容易一次完成？" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#radar"><img src="screenshots/radar.png" alt="存储方案选型评估" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#polar"><img src="screenshots/polar.png" alt="在线课堂并发负载 · 分时段" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#sankey"><img src="screenshots/sankey.png" alt="流水线算力 · 一个月的构建分钟" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#treemap"><img src="screenshots/treemap.png" alt="对象存储占用分布" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#unit-grid"><img src="screenshots/unit-grid.png" alt="每 100 名新用户，38 名来自好友邀请" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#heatmap"><img src="screenshots/heatmap.png" alt="支付在迭代 4 出的事故" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan"><img src="screenshots/axonometric-plan.png" alt="三层办公区：团队真正落座的地方" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#exploded"><img src="screenshots/exploded.png" alt="应用三层结构：一个产品的拆解" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#high-level"><img src="screenshots/high-level.png" alt="K8s 数据栈全景" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#medallion"><img src="screenshots/medallion.png" alt="五层奖章架构 · 季度调研数据" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#it-state"><img src="screenshots/it-state.png" alt="现行 IT 版图 · 数据平台建成之前" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#dp-integration"><img src="screenshots/dp-integration.png" alt="数据平台集成拓扑" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#dp-security-matrix"><img src="screenshots/dp-security-matrix.png" alt="平台访问矩阵" width="420"></a></td>
  </tr>
  <tr>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#packet-structure"><img src="screenshots/packet-structure.png" alt="每个字段都有固定的位范围" width="420"></a></td>
    <td><a href="https://inupedia.github.io/diagram-design-cn/#procedure-chart"><img src="screenshots/procedure-chart.png" alt="一张报销单等了一天才审核" width="420"></a></td>
  </tr>
</table>

</details>

本地打开画廊：

```bash
open skills/diagram-design-cn/assets/index.html
# 或：python3 -m http.server -d skills/diagram-design-cn/assets 8765
```

---

<p align="center">
  <img src="./assets/readme/workflow.svg" width="100%" alt="从描述到成稿的四步流程">
</p>

## 它做什么

在上游 [diagram-design](https://github.com/cathrynlavery/diagram-design) 全部能力之上，加上中文层：

- **中文排版与字体**：Noto Sans / Serif SC + Geist Mono；交付时按用字子集化内嵌
- **统一质量门**：结构、几何、中文阅读检查一次跑完
- **可持续同步**：`upstream/` 只读镜像，改动进 `overlay/`，版本格式为 `<上游版本>-cn.<修订>`

也可重绘 draw.io / Mermaid / Excalidraw / PlantUML，并导出 SVG / PNG / PDF。

## 安装

技能目录是仓库内已构建的 `skills/diagram-design-cn/`。

| 环境 | 方式 |
|---|---|
| Codex / skills CLI | `npx skills add https://github.com/Inupedia/diagram-design-cn --skill diagram-design-cn` |
| Claude Code | 加为插件，或把 `skills/diagram-design-cn` 拷进项目技能目录（见 `.claude-plugin/plugin.json`） |
| Cursor | 启用本技能目录，或指向 `skills/diagram-design-cn` |

### MCP（可选）

```json
{
  "mcpServers": {
    "diagram-design-cn": {
      "command": "python3",
      "args": ["<安装路径>/skills/diagram-design-cn/scripts/mcp_server.py"]
    }
  }
}
```

提供 `check` / `render` / `export`；`check` 含中文规则提示。

## 一分钟上手

```bash
# 质量门（结构 + 几何 + 中文排版）
python3 skills/diagram-design-cn/scripts/check.py skills/diagram-design-cn/assets/example-architecture.html

# 成稿内嵌中文字体子集（离线可打开）
python3 skills/diagram-design-cn/scripts/embed_fonts.py 图.html

# 导出 SVG / PNG / PDF
python3 skills/diagram-design-cn/scripts/export.py 图.html --format png -o 图.png --scale 2
```

类型路由与写作规范：[`skills/diagram-design-cn/SKILL.md`](skills/diagram-design-cn/SKILL.md)。

## 与上游的关系

| | 说明 |
|---|---|
| 上游 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) — 类型、导入、几何、MCP、动效基线 |
| 中文参考 | [patrick-xin/diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh) — 中文排版、字体、皮肤、阅读检查实践 |
| 本仓库 | 上游能力全量保留；中文层可独立演进 |

维护说明：[`docs/maintaining.md`](docs/maintaining.md) · 本地化规范：[`docs/localization-guide.md`](docs/localization-guide.md)

## 仓库布局

```
upstream/                 # 上游只读镜像
overlay/                  # 中文覆盖层：add / replace / patches / strings
skills/diagram-design-cn/ # 构建产物（已提交，安装即用）
tools/                    # sync / build / gallery / e2e / CI
tests/  e2e/  docs/
```

改中文内容只动 `overlay/`，然后：

```bash
python3 tools/build_skill.py
python3 tools/build_skill.py --check
```

## 开发环境

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
python -m playwright install chromium
python tools/check_project.py --tests
python tools/e2e_render.py
```

检查与导入、SVG 导出只需标准库；字体内嵌需要 `fonttools` + `brotli`；PNG / PDF / 阅读检查需要 Playwright。

## 许可

MIT。见 [`LICENSE`](LICENSE)、[`NOTICE`](NOTICE)、[`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md)。
