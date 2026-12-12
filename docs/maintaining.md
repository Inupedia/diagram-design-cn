# 维护手册

面向本仓库维护者：如何改中文层、跟进上游、发版。日常写图的人读 `SKILL.md` 即可。

## 1. 三条铁律

1. **`upstream/` 只读。** 任何手工改动会被 `tools/sync_upstream.py --check` 抓到。中文化一律进 `overlay/`。
2. **`skills/diagram-design-cn/` 只由构建生成。** 不要手改产物；改完 overlay 后跑 `python3 tools/build_skill.py`。
3. **禁止 force push。** 上游同步开新分支 + PR，同名分支已存在就跳过，不覆盖进行中的本地化。

## 2. 改中文内容

| 你想改什么 | 放哪里 |
|---|---|
| 上游已有文件的中文版 | `overlay/replace/<技能内路径>`，写完 `--relock` |
| 中文独有文件 | `overlay/add/<技能内路径>` |
| 上游脚本必须动几行 | `overlay/patches/*.patch` + 逻辑进 `overlay/add/scripts/cn_hooks.py` |
| 动效控制器文案 | `overlay/strings/motion-controller.json` |
| 不发的上游文件 | `overlay/drop.json` |

写作与验收标准：[`localization-guide.md`](localization-guide.md)。

```bash
python3 tools/build_skill.py                 # 写出产物与 build-report.json
python3 tools/build_skill.py --relock all  # 复核全部 replace 文件对应的上游哈希
python3 tools/build_skill.py --strict        # 有未翻译 / 过期译文 / 补丁失败即退出 1
python3 tools/build_gallery.py               # 重生成画廊 index.html
```

## 3. 跟进上游

在本仓库对 Codex 说“更新到上游 diagram-design 最新版本”，也可显式调用 [`$diagram-design-cn:sync-upstream`](../.agents/skills/sync-upstream/SKILL.md)。已经安装开发依赖时用 `.venv/bin/python` 运行下面的命令。

```bash
python3 tools/maintain_upstream.py prepare   # 同步镜像，打印需复核的差异
python3 tools/maintain_upstream.py review    # 续做时重新查看，必要时加 --base-ref
python3 tools/maintain_upstream.py finish    # 本地化完成后重建、同步 README 元数据和截图、验收
```

`prepare` 可用 `--ref` 指定上游版本。需要 PR 正文时可用 `python3 tools/drift_report.py --markdown drift.md`。

- 上游版本变化时 `overlay/release.json` 的 `cn_revision` 自动归 1。
- `drift_report.py` 退出码 2 = 需要人工本地化；GitHub Actions 会开 **draft PR** 并打 `needs-localization`。
- 工作流：`.github/workflows/upstream-sync.yml`（每周一 + 手动）。配置 `SYNC_TOKEN` 后 PR 上才会跑 CI。

在本仓库使用同步技能即可让 Codex 完成差异复核、中文提示词改写、受影响样例更新和最终验收。同步技能每次按[本地化规范](localization-guide.md)与[中文视觉设计](../overlay/add/references/chinese-visual-design.md)执行。已有中文替换的文件逐路径核对上游变更，改好后再 `--relock`。

## 4. 版本号

格式：`<上游版本>-cn.<修订>`，例如 `2.6.185-cn.1`。

- 上游版本来自 `UPSTREAM.lock.json`
- 修订号来自 `overlay/release.json` 的 `cn_revision`
- 只改中文层时：把 `cn_revision` +1 后构建
- 跟进上游后：修订号已归 1，按需再加

## 5. 测试门禁

```bash
python3 tools/sync_upstream.py --check
python3 tools/gen_metrics.py --check
python3 tools/build_skill.py --check
python3 tools/build_gallery.py --check
python3 tools/check_project.py --skip-family
python3 -m pytest tests -q
python3 tools/run_upstream_verifiers.py
python3 tools/e2e_render.py
```

CI（`.github/workflows/ci.yml`）跑前六项 + 上游校验器。Pages（`pages.yml`）把画廊内嵌字体后部署。

## 6. 发版清单

1. `build_skill.py --strict` 干净（或已知项已记账）
2. 测试与 e2e 通过
3. 更新 `CHANGELOG.md`
4. 推 `main`（快进，不 force）
5. 确认 Actions：CI 绿、Pages 部署成功、如有上游 PR 再人工合并
