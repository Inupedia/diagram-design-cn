<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/hero-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/hero-light.png">
    <img src="./assets/readme/hero-light.png" width="100%" alt="diagram-design-cn — 面向编码智能体的现代中文图表技能，支持 56 种图表类型与离线单文件 HTML 交付">
  </picture>
</p>

## 简介与用法

用中文描述想表达的系统、流程或数据，编码智能体即可生成一份**纯离线、可独立打开的单文件 HTML 图表**（内置矢量 SVG 与按字子集化的中文字体），并支持导出为 SVG、PNG 与矢量 PDF。

在终端运行以下命令安装技能：

```bash
npx skills add https://github.com/Inupedia/diagram-design-cn --skill diagram-design-cn
```

安装完成后，直接向智能体发送绘图需求：

> 用 diagram-design-cn 画一张订单服务的生产架构图，标出 API 网关、订单服务、消息队列和数据库，以及它们之间的调用关系。

### 常用工作流与工具入口

| 能力 | 用法 / 入口 | 说明 |
|---|---|---|
| **离线重绘本地源码** | `/import-drawio` · `/import-mermaid` · `/import-excalidraw` · `/import-plantuml` | 从当前工作区自有图表源码提取确定性结构 IR，丢弃旧样式并用中文设计体系重绘 |
| **多格式导出** | `/export-diagram` / `scripts/export.py` | 前置质量门校验 + 自动临时内嵌中文字体，支持 SVG / PNG / 矢量 PDF（PNG/PDF 内置 Chromium 沙箱、请求白名单与 `--channel msedge\|chrome`） |
| **皮肤与品牌档案** | `/profile` / `scripts/reskin.py` | 内置蓝图、灰阶印刷、石墨 3 套预设及新中式、中国红、终端皮肤；可从本地 CSS / SCSS / JSON 设计令牌离线生成品牌档案 |
| **环境自检与 MCP** | `/doctor` / `scripts/mcp_server.py` | 只读检测 Python、字体子集依赖与浏览器渠道；内置 stdio MCP 服务提供 `check`、`render`、`export` 三个工具 |

## 核心特点

- **国内产品设计语言**：对标飞书、钉钉、阿里云与 Arco / TDesign / AntV 设计体系，采用科技蓝焦点色、冷灰中性墨与无衬线黑体数字；遵循大陆国标标点（GB/T 15834）、横排坐标轴单位与“红涨绿跌”财务语义，告别欧美 SaaS“AI 紫”、等宽数字与政企 PPT / Visio 机械感。
- **本土技术与业务语境**：生成规范与全画廊示例原生覆盖国内主流技术栈与业务场景（通义千问 / DeepSeek、MySQL / StarRocks、RocketMQ、小程序、企微 / 飞书协同、微信支付 / 支付宝、ODS–ADS 数仓分层、《个保法》与等保 2.0 合规等），拒绝生硬翻译腔。
- **56 种布局 + 12 种语义模式，真实代码库“无证据不画线”**：除常规架构、流程、立体拆解与数据信息图外，内置队列瓶颈、生命周期相位、安全黄金路径、问题调查、线路条带与 DDD 上下文映射等 12 种行为语义模式；绘制真实仓库架构时要求附带源码行号级证据台账（Claims ledger），杜绝臆造调用关系。
- **纯离线零外联与自动质量门**：默认主流程不联网、不外链 Google Fonts、不抓取外部网页；中文字体按用字子集化内嵌单文件 HTML，出图前自动校验无障碍、正交连线净空、文字溢出与 360px 窄屏可读性。
- **持续同步上游**：长期跟进原版 [diagram-design](https://github.com/cathrynlavery/diagram-design) 的新图表类型、校验器与导出安全加固，通过双层主权架构与自动化门禁长期保护中文视觉与本土书写规范。

## 成品画廊

<p align="center">
  <a href="https://inupedia.github.io/diagram-design-cn/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/section-gallery-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/readme/section-gallery.svg">
      <img src="./assets/readme/section-gallery.svg" width="100%" alt="成品画廊 · 打开在线预览切换浅色、深色与讲解版">
    </picture>
  </a>
</p>

画廊收录 56 种图表类型（287 份浅色、深色、讲解及变体示例，含 10 组可交互分步动效）。点击 **[在线画廊 ↗](https://inupedia.github.io/diagram-design-cn/)** 或下方任意缩略图即可进入精览，支持切换浅色、深色与讲解模式。

### 交互拓扑与问题调查

| [交互拓扑 · 点击服务追踪下单与仓配履约，按协议筛选连接](https://inupedia.github.io/diagram-design-cn/#explore) | [问题调查 · 汇合工单重开记录与客户留言，排查重复进线根因](https://inupedia.github.io/diagram-design-cn/#problem-investigation) |
| --- | --- |
| [![下单请求如何落库并异步触发仓配履约？](screenshots/explore.png)](https://inupedia.github.io/diagram-design-cn/#explore) | [![工单结案后，客户为什么又来咨询？](screenshots/problem-investigation.png)](https://inupedia.github.io/diagram-design-cn/#problem-investigation) |

### 新增语义模式与变体

<table>
  <tr>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-context-map"><img src="screenshots/architecture-context-map.png" alt="在线商城的六个限界上下文如何划分上下游与防腐层？" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#punch-card"><img src="screenshots/punch-card.png" alt="生产发布集中在工作日午后，周四 15～18 点达 24 次峰值" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#timeline-route-strip"><img src="screenshots/timeline-route-strip.png" alt="北环主干光缆按比例跨越哪些站点与折断区间？" width="100%"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-context-map"><strong>DDD 上下文映射图 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#punch-card"><strong>打孔卡矩阵 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#timeline-route-strip"><strong>线路条带图 ↗</strong></a></td>
  </tr>
</table>

### 分步动效演示

<table>
  <tr>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#exploded-ai-stack-animated"><img src="assets/readme/motion-ai-stack.gif" alt="大模型应用技术栈：对话框下面的六层（分步动效）" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#exploded-keyboard-animated"><img src="assets/readme/motion-keyboard.gif" alt="机械键盘拆解：指尖下面的六层（分步动效）" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan-warehouse-animated"><img src="assets/readme/motion-warehouse.gif" alt="电商前置仓：从卸货到发运（分步动效）" width="100%"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#exploded-ai-stack-animated"><strong>AI 技术栈拆解（动效）↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#exploded-keyboard-animated"><strong>机械键盘拆解（动效）↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan-warehouse-animated"><strong>立体仓储动线（动效）↗</strong></a></td>
  </tr>
</table>

### 精选静态示例

<table>
  <tr>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#exploded"><img src="screenshots/exploded.png" alt="应用三层拆解：核心业务逻辑居中独立" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan"><img src="screenshots/axonometric-plan.png" alt="研发办公区平面：工位、协作区与焦点会议室" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#mindmap"><img src="screenshots/mindmap.png" alt="短视频账号运营拆解为五大核心板块" width="100%"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#exploded"><strong>爆炸图 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan"><strong>立体平面图 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#mindmap"><strong>思维导图 ↗</strong></a></td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#sankey"><img src="screenshots/sankey.png" alt="每月 1.2 万分钟构建机时中，1,000 分钟消耗在抖动重跑" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#loop"><img src="screenshots/loop.png" alt="六步循环每转一圈都增厚社区知识库，驱动企业订阅转化" width="100%"></a></td>
    <td width="33%" align="center" valign="middle"><a href="https://inupedia.github.io/diagram-design-cn/#unit-grid"><img src="screenshots/unit-grid.png" alt="每 100 名新注册用户，38 名来自微信好友分享" width="100%"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sankey"><strong>桑基图 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#loop"><strong>飞轮图 ↗</strong></a></td>
    <td align="center"><a href="https://inupedia.github.io/diagram-design-cn/#unit-grid"><strong>单元格图 ↗</strong></a></td>
  </tr>
</table>

### 皮肤预设与本地源码重绘

| 蓝图 | 灰阶印刷 | 石墨 |
|---|---|---|
| [![蓝图预设 · 线上告警分流](screenshots/preset-blueprint.png)](https://inupedia.github.io/diagram-design-cn/#preset-blueprint) | [![灰阶印刷预设 · 线上告警分流](screenshots/preset-mono-print.png)](https://inupedia.github.io/diagram-design-cn/#preset-mono-print) | [![石墨预设 · 线上告警分流](screenshots/preset-graphite.png)](https://inupedia.github.io/diagram-design-cn/#preset-graphite) |

| draw.io | Excalidraw | PlantUML（另支持 Mermaid 重绘） |
|---|---|---|
| [![订单请求经网关鉴权、路由与落库链路](screenshots/import-drawio.png)](https://inupedia.github.io/diagram-design-cn/#import-drawio) | [![无效线索怎么退回修正？](screenshots/import-excalidraw.png)](https://inupedia.github.io/diagram-design-cn/#import-excalidraw) | [![访问令牌过期后如何无感刷新并重试？](screenshots/import-plantuml.png)](https://inupedia.github.io/diagram-design-cn/#import-plantuml) |

<details>
<summary>展开完整 56 种图表类型目录（点击任意缩略图进入在线预览）</summary>

<table>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture"><img src="screenshots/architecture.png" alt="AI 客服请求如何完成检索与生成？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sequence"><img src="screenshots/sequence.png" alt="扫码点单如何从提单走到展示取餐码？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#high-level"><img src="screenshots/high-level.png" alt="采集、加工与分析都绕不开 MinIO 对象存储" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-delta"><img src="screenshots/architecture-delta.png" alt="订单履约改走消息队列：派单器下线，订单服务升 v2" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#deployment"><img src="screenshots/deployment.png" alt="结算服务：ACK 三副本承载，MySQL 主库是唯一单点" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#state"><img src="screenshots/state.png" alt="一篇内容从草稿提审到归档清理经历哪些状态？" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#event-modeling"><img src="screenshots/event-modeling.png" alt="选座购票三阶段：每条用户指令如何沉淀事件并刷新界面？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#er"><img src="screenshots/er.png" alt="内容社区以“文章”为聚合根串联作者与多维标签" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#db-schema"><img src="screenshots/db-schema.png" alt="删除订单仅级联清理明细，客户与发票受外键保护" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#requirement-traceability"><img src="screenshots/requirement-traceability.png" alt="三条合规需求均已落地设计，大额退款复核尚缺验证用例" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#uml-class"><img src="screenshots/uml-class.png" alt="微信支付与支付宝如何统一接入收单服务？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#data-flow"><img src="screenshots/data-flow.png" alt="原始业务数据如何跨四类角色加工为只读看板？" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#process"><img src="screenshots/process.png" alt="季度入户调查如何跨五个部门完成七步交付？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#swimlane"><img src="screenshots/swimlane.png" alt="一笔采购申请如何跨四个部门流转签收？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#service-blueprint"><img src="screenshots/service-blueprint.png" alt="诊间缴费反复失败，症结在患者看不见的医保结算超时" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#org-chart"><img src="screenshots/org-chart.png" alt="研发中心分工：小程序端仍缺负责人" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#tree"><img src="screenshots/tree.png" alt="订单系统拆成商品、支付、风控三个业务域" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-modular"><img src="screenshots/architecture-modular.png" alt="AI 编排引擎居中，串起需求接入、自动评测与灰度发布" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dependency"><img src="screenshots/dependency.png" alt="四个包共同依赖 shared-types，且与 utils 存在一处循环引用" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#git-graph"><img src="screenshots/git-graph.png" alt="线上支付热修先发 v2.4.1，再随发布分支合回主干" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#wardley"><img src="screenshots/wardley.png" alt="智能体编排正快速产品化，自研重心应收敛到业务效果评测" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#nested"><img src="screenshots/nested.png" alt="数据访问权限由全公司向核心机密库五层收窄" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#packet-structure"><img src="screenshots/packet-structure.png" alt="64 位定长帧头按统一标尺等比切分字段位宽" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#layers"><img src="screenshots/layers.png" alt="产品的差异化主要落在智能体框架层" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#fishbone"><img src="screenshots/fishbone.png" alt="排查五类疑点后，确认订单表缺失联合索引导致 P99 延迟翻 4 倍" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sbgn"><img src="screenshots/sbgn.png" alt="己糖激酶催化首步磷酸化，耗能将葡萄糖留在细胞质内" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#kanban"><img src="screenshots/kanban.png" alt="“进行中”积压 4 项超出在制上限，商户标签回刷因权限受阻" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#timeline"><img src="screenshots/timeline.png" alt="App 2.0 从立项到全量发布历时 13 个月" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#steps"><img src="screenshots/steps.png" alt="补填专项附加扣除是年度汇算退税的关键一步" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#journey"><img src="screenshots/journey.png" alt="试用第一周的情绪低谷出现在无预警撞到用量限额" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#story-map"><img src="screenshots/story-map.png" alt="首期切出四步最小闭环，部门行级权限留作第二批高风险项" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#gantt"><img src="screenshots/gantt.png" alt="App 2.0 重构十二周排期：前端重构是关键路径" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#schedule-network"><img src="screenshots/schedule-network.png" alt="优惠券接口有 2 天时差，其余四道工序决定 11 天工期" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#quadrant"><img src="screenshots/quadrant.png" alt="八项智能体候选中，代码评审助手最适合首期立项" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#flowchart"><img src="screenshots/flowchart.png" alt="线上告警先热修还是立即回滚？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#pyramid"><img src="screenshots/pyramid.png" alt="千分之一的头部创作者，牵引九成社区内容消费" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#venn"><img src="screenshots/venn.png" alt="数据产品经理处在工程、分析与业务的三环交汇处" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#waterfall"><img src="screenshots/waterfall.png" alt="存储分层与预留实例抵消了全部扩容与算力增支" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#line"><img src="screenshots/line.png" alt="付费版周活跃用户 12 周增至 4.4 万" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#scatter"><img src="screenshots/scatter.png" alt="计划 A-17 以中低曝光跑出近 4% 高转化率" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dumbbell"><img src="screenshots/dumbbell.png" alt="改版后，哪些自助流程更容易一次完成？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#radar"><img src="screenshots/radar.png" alt="实时分析引擎选型：Apache Doris 五维表现最均衡" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#polar"><img src="screenshots/polar.png" alt="在线直播课晚间 18～21 时迎来全天并发最高峰" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#bar"><img src="screenshots/bar.png" alt="内容营销贡献了三分之一的新增用户" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#treemap"><img src="screenshots/treemap.png" alt="短视频素材占近四分之一容量，是增速最快的存储项" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#infographic-retro"><img src="screenshots/infographic-retro.png" alt="发布提速 2.4 倍，但灰度发布仍占据近半交付耗时" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#heatmap"><img src="screenshots/heatmap.png" alt="支付核心在第 4 迭代因发版回归飙至 47% 失败率" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-spatial"><img src="screenshots/architecture-spatial.png" alt="每笔支付在 25 毫秒内完成规则、特征与模型三道判定" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#medallion"><img src="screenshots/medallion.png" alt="原始订单经四次晋升沉淀为经营指标，全程单向入湖不回流" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#it-state"><img src="screenshots/it-state.png" alt="三路业务数据靠共享盘中转，报表分发卡在人工上传" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dp-integration"><img src="screenshots/dp-integration.png" alt="三类数据源统一入湖，下游全部经联邦查询引擎取数" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dp-security-matrix"><img src="screenshots/dp-security-matrix.png" alt="业务消费方只能通过指标目录只读取数" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#procedure-chart"><img src="screenshots/procedure-chart.png" alt="一张报销单等了一天才审核" width="100%"></a></td>
    <td width="33%"></td>
  </tr>
</table>

</details>

## 致谢

- 图表模板、导入和导出能力来自上游项目 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)。
- 中文排版、字体嵌入、主题样式和可读性检查参考了 [patrick-xin/diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh)。

## 友链

- [LINUX DO](https://linux.do) — 真诚、友善、团结、专业的技术社区
