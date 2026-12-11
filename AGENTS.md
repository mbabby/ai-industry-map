# 维护约定

## 一、定位、三层架构与双端分工

- **核心定位**：本仓库是服务于**投资研究与产业/职业转型**的硬核公开研究底稿（唯一结构化主源，入口是 `README.md` 与 `docs/thesis-tracker.md`）。不追求做成泛泛百科全书，只沉淀真正能改变判断、验证商业算账与支撑决策的证据。
- **私人工作区边界（Notion）**：Notion 承担「宽进原始输入资料库（含每日自动检索简报、碎片播客速记）+ 私人投资持仓/买卖计划/硬风控规则（不公开部分）+ 顶层总览导航」；不再在 Notion 的 10 个子板块中与 GitHub 逐字镜像维护。
- **宽进严出晋升闸门（2026-12-11 起执行）**：
  - 日更自动抓取简报默认只留在 Notion，不直接同步进本仓库；
  - 每两周仅从 Notion 晋升 1–2 份真正能**改写板块活结论、补齐标的池连续季度数据或触发证伪线**的硬核材料进 `notes/`，且每次晋升须同步修订对应的 `topics/`、`companies/` 或 `docs/thesis-tracker.md`；
  - 每季度财报季集中更新 `companies/` 连续季度指标斜率，并对 `docs/thesis-tracker.md` 逐条复盘（强化 / 削弱 / 修正 / 证伪）。
- **三层内容结构**：
  1. `notes/`（原始输入层）：单期播客、研报与深度实证笔记，保留历史时点与原始口径，只增不改；新增笔记统一按 `templates/note.md` 在顶部写 6 行 YAML frontmatter（`date / type / primary_topic / cross_topics / companies / summary`）。
  2. `topics/`、`companies/` 与 `docs/thesis-tracker.md`（活结论与证伪层）：每个板块顶部直接迭代「当前核心判断 + 关键争论与证伪线」，历史观察收进 `<details>` 折叠归档；单家核心公司集中在 `companies/` 维护（中美核心标的池严控 15–20 家，含连续季度指标趋势表）。
  3. 自动索引层：`notes/README.md`、各板块“共N个入口”计数、`companies/README.md`、各公司反向关联、`catalog.json` 与根目录 `README.md` 版本行，统一由 `python3 scripts/build_map.py` 自动生成与同步，禁止纯手工维护。

## 二、写作与发布硬规则

- 保留来源、记录时点、推论与待核验标记；更正历史结论时记录修订日期和证据。
- 新材料先区分事实、来源主张、讨论和假设；不把规划写成落地，不把估值写成收入。
- 公开前必须运行 `python3 scripts/build_map.py`（或 `--check`），确保零断链、JSON 合法、且不含个人路径、联系方式、账户、凭证、私人工作区链接和个人仓位规则。
- 不将第三方资料统一标成开源许可；遵守 `RIGHTS.md`。
