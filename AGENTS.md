# 维护约定

## 一、三层架构与双端分工

- **唯一公开主源（GitHub）**：本仓库是公开版中文 AI 产业链研究地图的唯一结构化主源，入口是 `README.md`。
- **私人工作区边界（Notion）**：Notion 仅承担「原始输入资料库 + 私人投资研究/仓位/风控规则（不公开部分）+ 顶层总览导航」；不再在 Notion 的 10 个子板块中与 GitHub 逐字镜像维护，避免双端计数漂移与双倍维护税。
- **三层内容结构**：
  1. `notes/`（原始输入层）：单期播客、研报与深度笔记，保留历史时点与原始口径，只增不改；新增笔记统一按 `templates/note.md` 在顶部写 6 行 YAML frontmatter（`date / type / primary_topic / cross_topics / companies / summary`）。
  2. `topics/` 与 `companies/`（活结论层）：每个板块顶部直接迭代「当前核心判断 + 关键争论与证伪线」，历史观察收进 `<details>` 折叠归档；单家核心公司集中在 `companies/` 维护，不把第 10 板块变成大杂烩。
  3. 自动索引层：`notes/README.md`、各板块“共N个入口”计数、`companies/README.md`、各公司反向关联、`catalog.json` 与根目录 `README.md` 版本行，统一由 `python3 scripts/build_map.py` 自动生成与同步，禁止纯手工维护。

## 二、写作与发布硬规则

- 保留来源、记录时点、推论与待核验标记；更正历史结论时记录修订日期和证据。
- 新材料先区分事实、来源主张、讨论和假设；不把规划写成落地，不把估值写成收入。
- 公开前必须运行 `python3 scripts/build_map.py`（或 `--check`），确保零断链、JSON 合法、且不含个人路径、联系方式、账户、凭证、私人工作区链接和个人仓位规则。
- 不将第三方资料统一标成开源许可；遵守 `RIGHTS.md`。
