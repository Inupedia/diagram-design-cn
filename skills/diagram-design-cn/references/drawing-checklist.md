## 4. 通用反模式

下列做法会让任何类型的图退化成廉价模板或“AI 味”草图：

| 反模式 | 为什么失败 |
|---|---|
| 深色 + 青紫辉光 / 无意义渐变 | 看似“科技感”，实则稀释信息层级 |
| 把默认焦点换成靓紫 / 紫罗兰 | 欧美 SaaS / “AI 紫”气质；国内默认用科技蓝焦点，品牌色走 onboarding |
| 等宽字体排柱值、刻度、日期；竖排旋转的中文轴题 | “代码编辑器”观感、逼读者歪头；数值用黑体，单位横排在轴顶 |
| `「」` 引号、`18–21` 英文连接号、K / M、$、欧美占位场景与人名 | 一眼看出是翻译稿；按 [本土语境](chinese-visual-design.md) 写 “”、`18～21`、万 / 亿、¥ 与国内场景 |
| 政企 PPT 深色大箭头阶段条 / 老式 Visio 机械方框堆叠 | 陈旧呆板；用清爽编号眉题、轻表面分区与现代排版替代 |
| 每个节点左上角都硬贴 `API`/`EXT`/`STORE` 微型方框标签 | 制造视觉噪点；仅在异构角色易混淆时按需加极简角标或图标 |
| 拉宽汉字字距（`0.12em`–`0.3em` 标语风） | 破坏中文词组凝聚力；中文始终用自然字距（`0`–`0.04em`） |
| 用 mono 排普通中文正文或节点名 | mono 只给端口、命令、URL、字段等技术串 |
| 所有节点同一种盒子 | 抹掉层次 |
| 图例浮在图区中间，或自明图表硬塞冗余图例 | 占空间且分散注意力；仅在编码有歧义时放精简底部图例 |
| 箭头标签没有遮罩 | 线从字里穿过 |
| 竖排 `writing-mode` 文字放在箭头上 | 难读 |
| 默认三张等宽总结卡片 | 千篇一律，宽度要有变化 |
| 任何元素加阴影；`rounded-2xl` 大圆角 | 用表面层级与克制描边不用阴影；圆角 6～10px 或无 |
| accent 用在每个“重要”节点 | 焦点是 1～2 处编辑判断，不是信号系统 |
| 默认隐藏的信息（hover、`:target` 面板） | 无交互的默认画面必须承载全部事实；PNG、打印、嵌入只拿到这一帧（嵌套 `<title>` 例外，见 [animation.md](animation.md)） |
| 复刻 Mermaid 渲染器的布局 | 带进自动间距和走线，而不是编辑过的版式 |
| 只有颜色或动画承载状态与关系 | 必须有文字、符号或线型兜底 |
| 缩汉字、裁文字硬塞容器 | 加宽容器或换行，不缩字 |
| 为避线或凑预算改动源数据、先后关系、标识符 | 事实保真优先 |
| 违反 `SKILL.md` §7 任一条连线硬规则 | 直接不合格：斜线连线、标签贴线/压线、遮罩被后画节点截断、路径叠压、共用端口、从非端点盒背后穿过 |

各类型自己的反模式在 [类型路由](visual-type-guide.md) 链接的对应类型参考里。

---

## 7. 核心 SVG 基元

通用积木。类型专属基元（生命线、激活条、区域）在对应类型参考里。可选基元：

- 编辑旁注 → [primitive-annotation.md](primitive-annotation.md)
- 手绘变体 → [primitive-sketchy.md](primitive-sketchy.md)
- 图标库（服务器、数据库、K8s、云厂商、国内品牌等）→ [primitive-icons.md](primitive-icons.md)，按名字搜索片段，不通读全库；图库预览 [`assets/icons.html`](../assets/icons.html)
- 终端窗口变体 → [primitive-terminal.md](primitive-terminal.md)
- 可选讲解动效 → [animation.md](animation.md)

背景、点阵纸、箭头 marker、节点盒、箭头标签、图例的确切标记，以及每条连线规则的完整说明见 [primitives-core.md](primitives-core.md)。静态模板（`template.html`、`template-dark.html`、`template-full.html`）已定义背景与 `arrow`、`arrow-accent`、`arrow-link` 三种 marker；`template-motion.html` 只定义自己带前缀的 marker。

- **箭头**：默认 `muted`，主路径 `accent`，HTTP/API 与外部调用 `link`；可选、被动、返回、异步用虚线 `5,4`。先画线再画盒，线压在节点之下。
- **节点盒**：先画不透明 paper 遮罩矩形，再画 `rx=6`–`8` 的样式盒、无衬线 600 节点名与副标签（中文用 sans 11～12px，纯技术串用 mono）；类型短角标**按需添加**，不强求每个节点都带角落小方框。

六条强制连线规则在 `SKILL.md` §7，完整细节与边界情况见 [primitives-core.md“强制连线规则”](primitives-core.md)。

---

## 8. 布局与讲解卡片

结构几何落在 4px 网格上：节点原点、宽高、间距、内边距都能被 4 整除。字号按 [output-spec.md](output-spec.md) 的角色字阶，不按网格。允许值、离网例外与页面布局见 [layout-budget.md](layout-budget.md)。通用复杂度档位见 `SKILL.md` §8，逐类型上限见 [layout-budget.md](layout-budget.md)。

**总结卡片**：不用三张一样的通用卡片。变化处理：列宽如 `1.1fr 1fr 0.9fr`，白底、1px 细线边框、6px 圆角，无 `box-shadow`。标记与圆点变体见 [layout-budget.md“讲解卡片写法”](layout-budget.md)。

---

## 10. 交付前自检（品味门）

交付任何图表前逐条过门。

**类型匹配：**

- [ ] 行为或距离承载含义时，是否先选了语义模式并读了 [semantic-patterns.md](semantic-patterns.md)？
- [ ] 视觉类型适合这个布局（见 [visual-type-guide.md](visual-type-guide.md)）？画前说明了类型、模式、尺寸与删减，并得到确认或注明了假设？
- [ ] 表格或一段文字能不能做同样的事？（能就不画）
- [ ] 读了对应的类型参考？
- [ ] 若是导入：格式、尺寸、细节级别、受众已定？viewBox 与字阶匹配尺寸预设？保真台账准备好了？
- [ ] 若画的是可读的真实代码库：每条箭头是否都有代码证据并附上证据台账（见 [type-architecture.md“绘制真实代码库的架构图”](type-architecture.md)）？

**删除测试：** 能删掉某个节点、合并两个节点、删掉某条箭头或某个标签而读者依然理解吗？

**信号：**

- [ ] accent ≤2 处？图例覆盖每种用到的样式，且不多余？在类型的复杂度预算内？

**技术：**

- [ ] `python3 <技能目录>/scripts/check.py 图.html` 0 错误（一次涵盖上游 `self_check.py --offline`、几何连线与重叠检查 `verify_geometry.py` 及中文规则 `zh_check.py`）；使用命名档案时加 `--style-guide <生效配置.json>`。警告按实际内容处理。
- [ ] 先画线后画盒；每个箭头标签在不透明 `fill="{paper}"` 遮罩上并与线保持 6～10px 净空；图例是底部横条并为其多留约 60px viewBox；没有竖排文字。
- [ ] **`min-width` 等于 viewBox 宽度，SVG 包在局部 `overflow-x: auto` 容器里**（否则手机上整页横滚，或被 `overflow: hidden` 的祖先裁掉且没有滚动条；见 [output-spec.md](output-spec.md)）。
- [ ] 节点原点、尺寸、间距、内边距在 4px 网格上；字号在角色字阶上。
- [ ] 有动效时：无 JS 的完整静态帧可用，减弱动效下隐藏或禁用播放，控制器与 `template-motion.html` 逐字节一致。在仓库 checkout 中可额外运行 `python3 <repo-root>/upstream/scripts/verify-motion.py`；在已安装技能中除 `check.py` 外人工核验打印与 `?motion=static` 状态。

**中文与字体：**

- [ ] 内容、数值、身份与关系正确；中文用词自然，不是逐字直译。
- [ ] 本土语境：引号、范围号、日期、万 / 亿 / ¥ 写法正确；中文轴题横排；涨跌 / 状态色按语境只用一套；用户未指定对象时占位场景是国内读者熟悉的。
- [ ] 标题说清读图目的，焦点与阅读起点在首屏可识别，眉题和标签各有独立信息。
- [ ] 默认标题、节点名、数值与旁注用无衬线，端口、命令、URL 用 mono；品牌匹配使用公开精确 family/字重并经 `getComputedStyle` 核验，回退如实披露。
- [ ] 已运行 `embed_fonts.py`，SVG 字面栈与 HTML 栈一致；渲染后标题、节点、技术标签、中文回退都正常。
- [ ] 数据图与导入重绘按 [quality-workflow.md](quality-workflow.md) 核对源值与 ID 映射（`content_check.py`）；新成品按目标窗口用 `reading_check.py` 验证实际阅读字号与滚动策略。可读性按文字的实际背景判断，不能由令牌表推断整图 WCAG 合规。
