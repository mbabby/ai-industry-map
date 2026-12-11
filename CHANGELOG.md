# 更新日志

## 2026-12-11 · 升级为“投资与转型硬核研究底稿”架构 + 补齐中美算力/存储 5 大标的

- **定位与闸门升级**：修订 `AGENTS.md` 与 `README.md`，明确本仓库服务于投资研究与产业/职业转型底稿，确立“Notion 宽进 → GitHub 严出”晋升闸门与双周/季度财报复盘节奏。
- **核心判断与证伪追踪总表**：新建 [`docs/thesis-tracker.md`](docs/thesis-tracker.md)，集中沉淀 T1–T8 共 8 条跨产业链核心投资与商业命题、量化证伪阈值与季度复盘日志。
- **公司雷达升级为连续季度斜率模板并补齐 5 大关键节点**：升级 `templates/company.md`（引入连续季度硬指标趋势表与商业转型可借鉴点），新增 5 家中美核心标的卡片（[TSMC](companies/tsmc.md)、[阿里巴巴](companies/alibaba.md)、[SK 海力士](companies/sk-hynix.md)、[三星电子](companies/samsung-electronics.md)、[长鑫科技](companies/cxmt.md)），补齐制造咽喉、存储双雄与国产算力/存储链。

## 2026-12-11 · AI 应用板块结构性升级与增量补充

- **板块 07 架构改造**：重构 `topics/07-applications-delivery/README.md`，沉淀 AI 原生应用四类非共识商业模式范式（Service-as-Software 按结果/按单/分佣、极小团队弹性按量基建、成本坍塌 90%+ 动态路由、专业免费聚流+产业链广告买单），新增 7 家代表公司经济模型对照矩阵，并将证伪线扩展至“过路费毛亏、Run-Rate 脉冲口径、平台原生化反噬”。
- **公司雷达扩容**：在 `companies/` 新增 3 家 AI 原生应用标杆卡片（[Sierra](companies/sierra.md)、[OpenEvidence](companies/openevidence.md)、[Retell AI](companies/retell-ai.md)），补齐原雷达偏重算力与模型基座的短板。
- **增量实证笔记**：新增 2 份 AI 经济效益实证笔记（[AI 经济效益实证｜2026-12-09：EvenUp / Retell AI / Higgsfield](notes/2026-12-09-ai-economic-impact-evenup-retell-higgsfield.md)、[AI 经济效益实证｜2026-12-10：Moras / OpenEvidence / Sierra](notes/2026-12-10-ai-economic-impact-moras-openevidence-sierra.md)），主入 `07-applications-delivery`，交叉关联 `06-agents-software` 与 `10-capital-competition-governance`。
- 通过 `python3 scripts/build_map.py` 自动重建全库索引、`catalog.json` 与公司反向关联并完成脱敏与断链校验。

## 2026-12-04 · 增量补充

- 新增 1 份技术笔记（[技术笔记｜SK海力士与SanDisk的HBF（高带宽闪存）：架构定位、OCP标准与推理存储边界](notes/技术笔记-SK海力士与SanDisk的HBF高带宽闪存-架构定位-OCP标准与推理存储边界-4a5a24e3.md)），主入“计算、存储与制造”板块。
- 通过 `python3 scripts/build_map.py` 自动更新板块入口与计数、`companies/` 反向关联、`notes/README.md`、`catalog.json` 并完成全量校验。

## 2026-12-03 · 架构升级与增量补充

- **P0 自动化引擎**：新增 `scripts/build_map.py`（零第三方依赖）与 YAML frontmatter 模板（`templates/note.md`、`templates/company.md`），实现板块入口、计数、`catalog.json`、公司反向关联与断链/隐私脱敏的一键构建与校验。
- **P1 活结论与公司横向雷达**：新建 `companies/` 核心公司雷达（首批建档 Google / Anthropic / OpenAI / NVIDIA / Oracle / Snowflake / Palantir / Amazon 8 家核心标的，自动挂载全库关联笔记）；将“模型研发与开源”“Agent与基础软件”“应用与行业交付”“产业竞争、资本与治理”四个重点板块重构为“当前核心判断 + 证伪线 + 折叠历史观察”。
- **P2 双端分工边界**：在 `AGENTS.md` 与 `README.md` 中明确 GitHub 作为公开图谱唯一结构化主源，Notion 专注原始输入库与私人投资决策规则，消除双端手工同步与计数漂移。
- **增量笔记**：新增 2 份播客深度整理与行业延伸笔记（[播客笔记｜WallInside：Google五篇Harness RSI论文、三巨头算力闭环与AI应用股分化](notes/播客笔记-WallInside-Google五篇Harness-RSI论文-三巨头算力闭环与AI应用股分化-f1945699.md)、[播客笔记｜硅谷101：Claude证明黎曼猜想、形式化验证与AI时代数学的边界](notes/播客笔记-硅谷101-Claude证明黎曼猜想-形式化验证与AI时代数学的边界-7de20498.md)）。

## 2026-12-03 · 增量补充

- 新增 1 份北美具身智能一线专家圆桌笔记（[圆桌笔记｜北美 Physical AI 一线真话：数据金字塔、WAM 算账、触觉锁定与硬件大出清](notes/圆桌笔记-北美Physical-AI一线真话-数据金字塔-WAM算账-触觉锁定与硬件大出清-4f9ff2bd.md)）。
- 同步更新“具身智能与机器人”板块入口及新增观察，并更新 `notes/README.md`、`README.md` 与 `catalog.json` 索引。
- 公开版本已完成脱敏与本地链接/JSON 校验。

## 2026-12-02 · 增量补充

- 新增 3 份深度整理与专项研究笔记（[播客笔记｜硅谷101专访OceanBase CTO杨传辉：Agent时代数据库为何走向“湖库一体”](notes/播客笔记-硅谷101专访OceanBase-CTO杨传辉-Agent时代数据库为何走向湖库一体-1873b1ad.md)、[播客笔记｜硅谷101专访亚马逊CTO Werner Vogels：反FOMO、工程权衡与Vibe Coding真相](notes/播客笔记-硅谷101专访亚马逊CTO-Werner-Vogels-反FOMO-工程权衡与Vibe-Coding真相-e55016e3.md)、[Oracle（ORCL）｜高杠杆 AI 算力基建 × 多云数据库 23ai 专项研究](notes/Oracle-ORCL-高杠杆AI算力基建与多云数据库23ai专项研究-16507748.md)）。
- 同步更新“电力、数据中心与云”“Agent与基础软件”“产业竞争、资本与治理”三个板块入口及新增观察，并更新 `notes/README.md`、`README.md` 与 `catalog.json` 索引。
- 公开版本已完成脱敏（移除私人工作区链接与个人投资规则条款）与本地链接/JSON 校验。

## 2026-11-30 · 增量补充

- 新增 2 份播客深度整理笔记（[张小珺商业访谈录 158｜沈驿康 2026 复盘](notes/张小珺商业访谈录-158-沈驿康-2026-复盘-xAI-内幕-RSI-持续学习与预训练白盒-ac0cbdf1.md)、[硅谷101｜Alignment 2026 圆桌：真正能干活的 Agent 卡在哪里？](notes/硅谷101-Alignment-2026-圆桌-真正能干活的-Agent-卡在哪里-45182b05.md)）。
- 同步更新“模型研发与开源”“Agent与基础软件”“端侧AI与智能硬件”“产业竞争、资本与治理”四个板块入口及新增观察，并更新 `notes/README.md` 与 `catalog.json` 索引。
- 公开版本已完成脱敏与链接/索引校验。

## 2026-11-26 · 初始整理

- 建立十个产业板块、相对链接导航和完整资料索引。
- 收录既有学习笔记、研究讨论和光通信原始素材记录。
- 保留原有来源、历史日期、推论和待核验标记。
- 转换 Notion 专用格式、表格和文件链接，便于直接在 GitHub 阅读。
- 公开版本移除私人工作区链接，隐去个人路径、凭证与联系方式；附件单独检查。
- 一篇来源页没有正文，保留已有属性摘要并注明缺口。
- 本版本没有重新核验所有历史新闻、产品状态或财务数据。
