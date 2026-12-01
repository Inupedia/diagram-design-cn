# diagram-design-cn

面向编码智能体的**中文图表技能**：在上游 [diagram-design](https://github.com/cathrynlavery/diagram-design) 全部能力之上，加上中文排版、随包字体、统一质量门和可持续的上游同步。

当前版本 **`2.6.185-cn.1`**（上游 2.6.185 + 中文修订 1）。**54** 种图表类型，每种提供标准 / 深色 / 讲解三变体。

---

## 安装

技能目录是仓库内已构建的 `skills/diagram-design-cn/`（可直接给 Codex / Claude Code / Cursor 使用）。

### Codex / skills CLI

```bash
npx skills add https://github.com/Inupedia/diagram-design-cn --skill diagram-design-cn
```

### Claude Code

把本仓库加为插件，或将 `skills/diagram-design-cn` 拷进项目的技能目录。根目录 `.claude-plugin/plugin.json` 已写好清单。

### Cursor

在项目里启用本技能目录，或用 Agent Skills 指向 `skills/diagram-design-cn`。根目录 `.codex-plugin/plugin.json` 同样可用。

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

提供 `check` / `render` / `export` 三个工具；`check` 已包含中文规则提示。

---

## 一分钟上手

```bash
# 质量门（结构 + 几何 + 中文排版）
python3 skills/diagram-design-cn/scripts/check.py skills/diagram-design-cn/assets/example-architecture.html

# 成稿内嵌中文字体子集（离线可打开）
python3 skills/diagram-design-cn/scripts/embed_fonts.py 图.html

# 导出 SVG / PNG / PDF（自动补字体、先过质量门）
python3 skills/diagram-design-cn/scripts/export.py 图.html --format png -o 图.png --scale 2
```

类型路由与写作规范见 [`skills/diagram-design-cn/SKILL.md`](skills/diagram-design-cn/SKILL.md)。画廊预览：打开 [`skills/diagram-design-cn/assets/index.html`](skills/diagram-design-cn/assets/index.html)，或看 GitHub Pages（启用 Actions 后自动部署）。

---

## 与上游、中文参考版的关系

| | 说明 |
|---|---|
| 上游 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) — 类型、导入、几何、MCP、动效的功能基线 |
| 中文参考 | [patrick-xin/diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh) — 中文排版、字体、皮肤、阅读检查的实践来源 |
| 本仓库 | 上游能力全量保留 + 中文层可独立演进；`upstream/` 只读镜像，改动一律进 `overlay/` |

架构与维护流程见 [`docs/maintaining.md`](docs/maintaining.md) 与 [`docs/localization-guide.md`](docs/localization-guide.md)。

---

## 仓库布局

```
upstream/                 # 上游只读镜像（sync_upstream.py）
overlay/                  # 中文覆盖层：add / replace / patches / strings
skills/diagram-design-cn/ # 构建产物（已提交，安装即用）
tools/                    # sync / build / gallery / e2e / CI 辅助
tests/                    # 单元与集成测试
e2e/                      # 端到端用例与输出
docs/                     # 维护文档与 ADR
```

日常改中文内容只动 `overlay/`，然后：

```bash
python3 tools/build_skill.py
python3 tools/build_skill.py --check   # CI 同款可复现校验
```

---

## 开发环境

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
python -m playwright install chromium
python tools/check_project.py --tests
python tools/e2e_render.py
```

检查与导入、SVG 导出只需标准库；字体内嵌需要 `fonttools` + `brotli`；PNG / PDF / 阅读检查需要 Playwright。

---

## 许可与署名

MIT。版权归属见 [`LICENSE`](LICENSE) 与 [`NOTICE`](NOTICE)。第三方图标与字体许可见 [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md)。
