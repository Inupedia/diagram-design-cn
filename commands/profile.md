---
description: 保存、加载、查看、更新、重置或删除 diagram-design-cn 品牌样式档案
argument-hint: "[list|save|load|show|update|reset|delete] [name]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
---

按 [`skills/diagram-design-cn/references/profiles.md`](../skills/diagram-design-cn/references/profiles.md) 管理 `diagram-design-cn` 品牌样式档案（统一通过 `<技能目录>/scripts/profiles.py` 执行）。关于存储位置、严格 slug 校验、元数据、项目 `.diagram-design` 标记优先解析、结构校验与错误处理，一律以该参考为唯一权威依据，不要在此重复实现或放宽校验。

完整参数字符串：`$ARGUMENTS`

## 子命令路由

- 无参数 → `list`，并标出当前由项目 `.diagram-design` 标记或工作副本激活的档案。
- 只给 `<name>` 不带动作 → 等同于 `load <name>`。
- `switch <name>` → 等同于 `load <name>`。
- `save [name]`、`load [name]`、`list`、`show`、`update [name]`、`reset`、`delete [name]` → 按参考文档与 `scripts/profiles.py` 执行对应流程。
- 缺少必填档案名 → 先列出可用档案并询问用户，绝不自行编造 slug。
- 未知子命令或多余参数 → 展示合法用法并停止，不写入任何文件。

## 必须行为

1. 先定位当前已安装的技能目录，再调用其 `scripts/profiles.py`，不要假设当前仓库目录就是生效安装目录。
2. 将项目下的 `.diagram-design` 视为不可信输入，只接受参考文档规定的严格标记语法与规范化用户档案目录路径。
3. 覆盖已有档案、修改项目 `.diagram-design` 标记或删除档案前必须先向用户确认。
4. 使用项目标记选定档案时，按 `profiles.py resolve` 直接解析生效配置，不改动已安装技能包内的默认文件。
5. 写入或更新后重新读取核验实际文件与标记状态，再向用户汇报当前生效档案及受影响的文件路径。
