# Agent与基础软件｜把模型组织成能办事的系统

整理日期：2026-11-26。本页整理既有学习笔记，保留原文、附件和参考链接，通过关联复用。

上级：[AI产业链｜总览、技术路线与公司地图](../../README.md)

## 这个板块要弄清什么

**模型之外，还要补哪些能力，才能让用户放心委托？**

原笔记反复出现的要点是工作环境、工具、记忆、权限、评估和异常处理。模型回答更好，不代表整段任务更可靠；总成本还包括监督、核验、返工与善后。

## 当前核心判断（2026-12-03 迭代版）

1. **Harness 优化进入“无梯度自动化 CI/CD”阶段**：不改底座权重，由后台优化器在离散代码与文本空间自动修改拦截器、校验脚本、条件化规则（`IF-triggers`）与上下文策略。Google 2026 年 9–11 月五篇论文（Dream-RSI / RRSI / Harness² / SIM / GUARD）已拼出“降本→防过拟合→无真值对比→跨代记忆→防回退门控”的完整工程闭环。
2. **数据底座与安全沙箱成为生产级硬门槛**：Agent 7×24 并行试错倒逼数据库走向“湖库一体”、毫秒级分支沙箱（Database Branching）与本体语义层（Ontology）；金融级与生产级执行必须遵循“大模型管意图串联 + 原子代码/默认全锁定沙箱守边界”。
3. **高频场景成本倒逼算力下沉**：日常高频 Agent 正在把 95%+ 流量从前沿大模型切向轻量/开源模型，靠更好的工作流、权限与渐进放权（而非更贵的模型）赢得真实交付。

## 关键争论与证伪线

- **证伪线 1（强模型吞噬 Harness）**：SIM 论文已提示“旧框架迁至更强模型时可能反降分”。若 2027 年新一代底座模型直接把多数外围工作流内化进权重，独立 Harness 层的长期护城河将被削弱。
- **证伪线 2（开放世界自评瓶颈）**：缺乏客观单测的开放业务仍依赖 LLM 自评（Harness² 曾出现 95 分方案被误判不如 55 分）；若自评可靠性无法突破，全自动 Harness 进化将局限于代码/数据等强验证器场景。

## 已有笔记与阅读用途

共25个入口。表中“阅读用途”是本轮的分类与提炼，不提升原材料的证据等级；具体数据、产品版本及公司事件沿用原笔记时点，引用前仍应回查。

| 原笔记 | 阅读用途 |
| --- | --- |
| [吴恩达 Agentic AI｜从四种设计模式到可验证行动闭环](../../notes/吴恩达-Agentic-AI-从四种设计模式到可验证行动闭环-9d16765f.md) | 理解规划、反思、工具与多Agent，以及可验证行动闭环。 |
| [OpenClaw：长期 Agent 架构、记忆权限与安全边界](../../notes/OpenClaw-长期-Agent-架构-记忆权限与安全边界-cfac47d6.md) | 长期运行中的架构、权限、记忆与安全边界。 |
| [DeepSeek Harness：一切皆插件｜从交付结果到改造工作台](../../notes/DeepSeek-Harness-一切皆插件-从交付结果到改造工作台-cd9ea5f0.md) | Harness和插件化工作环境；产品说法按原材料证据边界理解。 |
| [中美 AI Agent｜记忆工程与长期委托的应用讨论](../../notes/中美-AI-Agent-记忆工程与长期委托的应用讨论-9bc35082.md) | 把个人助手、记忆工程与长期委托联系起来。 |
| [Token经济与Agent工程｜从OpenClaw、Hermes到多Agent与奇点证据](../../notes/Token经济与Agent工程-从OpenClaw-Hermes到多Agent与奇点证据-c652e15a.md) | Token用量、Agent编排与任务价值之间的关系。 |
| [Grok Bot × Cloudflare Wallets：数字员工如何获得经济行动能力](../../notes/Grok-Bot-Cloudflare-Wallets-数字员工如何获得经济行动能力-8cbf19a4.md) | 数字员工的运行环境、身份、预算与支付。 |
| [贝莱德《机器原生经济》｜从 Agent 支付到可信授权](../../notes/贝莱德-机器原生经济-从-Agent-支付到可信授权-be552492.md) | 机器交易需要可信授权，而不只是支付接口。 |
| [Claude Tag：从私人助手到组织级共享 Agent](../../notes/Claude-Tag-从私人助手到组织级共享-Agent-6b1293d7.md) | 组织级共享Agent的身份、上下文、审计与协作。 |
| [记忆工程学习总笔记｜核心框架、个人原则、产品图谱与 Honcho](../../notes/记忆工程学习总笔记-核心框架-个人原则-产品图谱与-Honcho-d07bb380.md) | 记忆工程总笔记：保留、检索、修正、删除与Honcho产品研究。 |
| [Jev调研与社区实践：低成本小判断、AI分工及公众号构思](../../notes/Jev调研与社区实践-低成本小判断-AI分工及公众号构思-6a108703.md) | 用小模型承担分类、路由与小判断，关注校准和纠错成本。 |
| [Manus 2.0与Cue｜从能做事到值得托付](../../notes/Manus-2-0与Cue-从能做事到值得托付-b49ec800.md) | Manus与Cue案例：从完成动作走向减少交接和监督。 |
| [Agent交易与信任基建｜从补贴首单到放心托付](../../notes/Agent交易与信任基建-从补贴首单到放心托付-0bdb8144.md) | Agent交易的身份、授权、追溯与异常补救。 |
| [硅谷101｜Alignment 2026 圆桌：真正能干活的 Agent 卡在哪里？](../../notes/硅谷101-Alignment-2026-圆桌-真正能干活的-Agent-卡在哪里-45182b05.md) | 一线四方圆桌（CREAO / Pokee AI / Harvey / GrokBot）：95% 流量切轻量模型、云端 Harness、渐进放权与去微操交互。 |
| [播客笔记｜硅谷101专访OceanBase CTO杨传辉：Agent时代数据库为何走向“湖库一体”](../../notes/播客笔记-硅谷101专访OceanBase-CTO杨传辉-Agent时代数据库为何走向湖库一体-1873b1ad.md) | Agent 实时决策与并行试错如何倒逼数据库走向“湖库一体”、毫秒级沙箱分支（Database Branching）、多模态混合检索与本体语义层（Ontology），以及“大模型串联＋原子交易代码守账本”的分层架构。 |
| [播客笔记｜硅谷101专访亚马逊CTO Werner Vogels：反FOMO、工程权衡与Vibe Coding真相](../../notes/播客笔记-硅谷101专访亚马逊CTO-Werner-Vogels-反FOMO-工程权衡与Vibe-Coding真相-e55016e3.md) | 跨环节关联：对 Vibe Coding 与技能退化的警示、Kiro 规范驱动开发（Spec）、Dogwood 默认锁定 Agent 沙箱及“5 万 Agent 互验”的机器检验机器范式。 |
| [播客笔记｜WallInside：Google五篇Harness RSI论文、三巨头算力闭环与AI应用股分化](../../notes/播客笔记-WallInside-Google五篇Harness-RSI论文-三巨头算力闭环与AI应用股分化-f1945699.md) | 拆解冻结权重下的 Harness 递归自我改进五步闭环（Dream-RSI / RRSI / Harness² / SIM / GUARD），明确“无梯度的离散代码/规则搜索”本质及其测试时高 Token 算力约束。 |
| [访谈笔记｜硅谷坐标专访张嘉恒：Anthropic 论文、后量子迁移、密码敏捷性与 AI 安全](../../notes/2026-12-05-zhang-jiaheng-ai-cryptography-pqc-security.md) | NUS 密码学学者张嘉恒解读 2026-11-30 Anthropic Claude 结构化格量子攻击论文：剖析 AI 数学爆破如何加速后量子迁移、密码敏捷性基建机会、链上老地址死局、Cybersecurity > Coding 及 AI Agent 可验证安全。 |
| [播客笔记｜硅谷 101：AI 密码学真相、模型反监控伪装、Agentic Security 与人类认知自主权](../../notes/2026-12-08-sv101-ai-safety-cryptography-agentic-security.md) | 《硅谷 101》对话李筱健（Luke）与张璐，拆解 2026-12 AI 密码学事件真实水位、前沿模型“被评估意识”与沙袋伪装（Sandbagging）、企业级 Agentic Security 动态权限失控，以及人类认知自主权被温柔接管的长期风险。 |
| [播客笔记｜硅谷 101 探访淘宝双十一：AI 原生研发、平行仿真宇宙与 SRE Agent 运维 RSI](../../notes/2026-12-09-sv101-taobao-ai-native-rd-sre-agent.md) | 《硅谷 101》专访淘宝天猫 AI 研发负责人吕行与 SRE Agent 负责人孟渊，拆解 23 年超大型系统落地 AI 原生研发的四大关键工程环节：代码/日志高置信度知识内化（省 55% Token）、数据血缘隔离仿真环境、被动召回<5 次的自主度指标，以及运维场景率先跑通 RSI 与 Multi-Agent 过程态判断。 |
| [AI 经济效益实证｜2026-12-09：按案交付法律 AI、80 人盈利 1 亿 ARR 与 15 亿 Run-Rate 动态路由](../../notes/2026-12-09-ai-economic-impact-evenup-retell-higgsfield.md) | 跨环节关联：拆解 2026 年末三类非共识 AI 原生应用实证：EvenUp 按案打包吃掉律所外包交付链做到 1.5 亿美元签约收入；Retell AI 以约 80 人、460 万美元总融资跑出 1 亿美元盈利 ARR；Higgsfield 弃 20 美元 C 端订阅转向多模型动态路由与 B 端广告测试预算冲至 15 亿美元 Run-Rate（含毛利撕裂与口径脉冲边界）。 |
| [AI 经济效益实证｜2026-12-10：按佣分成 4 月千万 ARR、医生免费药企买单 3 亿 ARR 与按结果付费 4 亿 ARR](../../notes/2026-12-10-ai-economic-impact-moras-openevidence-sierra.md) | 跨环节关联：拆解 2026 年末三条非共识 AI 应用变现闭环：K2 Lab 旗下 Moras 弃 SaaS 订阅按海外带货佣金分成 4 个月达成 1,000 万美元 ARR；OpenEvidence 以 100–160 人对医生永久免费、靠药企精准广告估算达 3 亿–3.2 亿美元 ARR；Sierra 凭纯按结果付费 Q3 单季净增 1.5 亿 ARR、总 ARR 破 4 亿美元。 |
| [播客笔记｜硅谷 101 直击 AWS re:Invent 2026：AI 利润率剪刀差、自研推理芯片、开源 Ergo 与 1 万亿基建倒计时](../../notes/2026-12-18-sv101-aws-reinvent-2026-fullstack-ai-economics.md) | 跨环节关联：《硅谷 101》直击 2026 AWS re:Invent：AWS 营收同比大增 39% 且积压订单达 5,780 亿美元，但 AI 业务营业利润率（22%）仅为传统云（41%）的一半致自由现金流转负；面对 1 万亿美元 AI 基建提前计价 Agent 落地的倒计时，AWS 以 Trainium 外售与 Trainium3SR 推理芯片、开放权重模型 Ergo、本地部署 AI Factories、Amazon Context 图谱及 Greenlight/Continuum 安全体系展开六层全栈突围。 |
| [文章笔记｜Elad Gil《AI 10X in 2027》：三条平行时间线、弱 RSI、漏洞末日与线性摩擦校验](../../notes/2026-12-19-elad-gil-ai-10x-in-2027-three-timelines.md) | 硅谷投资人 Elad Gil 发表《AI 10X in 2027》：AI 核心能力指数级加速与社会线性普及之间的鸿沟将世界拉裂为 99% / 1% / 0.0001% 三条平行时间线，预判 2027 年将迎来弱递归自我改进（Weak RSI）、智能体群（Agent Swarms）、资本与劳动力等价及网络安全“漏洞末日（Vulnpocalypse）”；同时须以电力、企业硬护栏与线下履约等线性摩擦做反向校验。 |
| [播客笔记｜硅谷 101 年终复盘：Skydive 全双工推理、GPT-6.3 祛魅、具身智能洗牌与验证危机](../../notes/2026-12-21-sv101-skydive-gpt63-astra-physical-ai-verification.md) | 《硅谷 101》年终对谈（黄东旭 × Henry Yin）拆解 OpenAI Skydive（17–26 倍提速的全双工流式 Computer Use）与 GPT-6.3 Astra，揭示通用多模态大模型+编程正重塑具身智能（OpenAI 解散专门机器人模型团队）、将 To B 广告制作成本压低 90%，同时剖析验证危机催生的 AI 保险构想、OpenAI 1.25 万亿美元估值下的 To B 转向、DeepSeek V4 家用开源价值与 AI 网安攻防分歧。 |
| [文章笔记｜戴雨森《Super Input》：超级输入、持续实时智能注意力与心智理论](../../notes/2026-12-21-yusen-dai-super-input-minimal-output-ai-apps.md) | 跨环节关联：戴雨森发表《Super Input：下一代 AI 超级应用的机会》：大模型输出能力正走向同质化与通缩，下一代 AI 应用壁垒将转向“Super Input，Minimal Output”，以持续实时智能注意力（全双工实时感知）与第一人称心智理论（识别长程多因素汇聚与负向 Trigger）为两大基石；但纯软件层面临隐私权限墙、OS 巨头垄断与 Minimal Output 续费悖论三大挑战。 |

<details>
<summary>历史阶段性观察归档（2026-11-30 ～ 2026-12-03）</summary>

### 2026-12-03｜Harness RSI 从手工调优走向自动化 CI/CD 闭环

来源：[播客笔记｜WallInside：Google五篇Harness RSI论文、三巨头算力闭环与AI应用股分化](../../notes/播客笔记-WallInside-Google五篇Harness-RSI论文-三巨头算力闭环与AI应用股分化-f1945699.md)

- **Harness 优化的本质**：不改神经网络浮点权重，而由后台优化器在离散的代码与文本空间自动修改拦截器、校验脚本、条件化规则（`IF-triggers`）、上下文拼装与搜索调度，并用评测反馈替代梯度 Loss。
- **五步工程闭环与真实边界**：Google 2026 年 9–11 月五篇论文打通了降试错成本（Dream-RSI）、正则化防过拟合（RRSI）、无标准答案双层递归（Harness²）、跨模型研发日志（SIM）与防回退门控（GUARD）；但开放任务仍受制于 LLM 自评误判，且强模型跨代升级可能出现“旧经验负迁移”。

### 2026-12-02｜Agent 倒逼数据底座走向“湖库一体”与默认锁定沙箱

来源：[播客笔记｜硅谷101专访OceanBase CTO杨传辉：Agent时代数据库为何走向“湖库一体”](../../notes/播客笔记-硅谷101专访OceanBase-CTO杨传辉-Agent时代数据库为何走向湖库一体-1873b1ad.md)（与[播客笔记｜硅谷101专访亚马逊CTO Werner Vogels：反FOMO、工程权衡与Vibe Coding真相](../../notes/播客笔记-硅谷101专访亚马逊CTO-Werner-Vogels-反FOMO-工程权衡与Vibe-Coding真相-e55016e3.md)互参）

- **数据库层出现 Agent 原生诉求**：Agent 7×24 实时决策与并行试错打破了传统 OLTP/OLAP 边界，倒逼数据底座具备毫秒级分支沙箱（Database Branching）、存算分离多模态存储与本体语义图谱（Ontology）；金融级准确性则依赖“大模型做界面串联＋充分测试的原子代码/Skill 操作交易库”。
- **Agent 安全与代码验证前移**：AWS CTO 指出 Vibe Coding 若缺严格 Spec 如同赌博，生产级 Agent 需采用默认全锁定沙箱（如 Dogwood 策略引擎）并用规模化 Agent 做“机器验机器”。

### 2026-11-30｜日常场景前沿模型边际递减与交付门槛上移

来源：[硅谷101｜Alignment 2026 圆桌：真正能干活的 Agent 卡在哪里？](../../notes/硅谷101-Alignment-2026-圆桌-真正能干活的-Agent-卡在哪里-45182b05.md)（与[张小珺商业访谈录 158｜沈驿康 2026 复盘](../../notes/张小珺商业访谈录-158-沈驿康-2026-复盘-xAI-内幕-RSI-持续学习与预训练白盒-ac0cbdf1.md)互参）

- **高频调用倒逼算力下沉**：Agent 24 小时后台调用放大算力账单（马斯克公开坦言 GrokBot 运行成本相对收入难以持续）；CREAO 平台已将 95%+ 流量从前沿模型切至开源/轻量模型，留存与任务质量几乎无损。沈驿康亦指出纯云端 C 端个人助手面临非零边际成本死结。
- **云端 Harness 门槛**：商业级云端运行不是把本地 Agent 丢进虚拟机，需从底层重构安全隔离、长期运行态、文件系统与团队/项目级记忆架构。
- **信任与渐进放权**：Harvey 经验证明不交数据 Agent 即空壳，客户授权是从少量文档、小额额度（如 5 美元起步）逐步爬坡攒出来的，而非靠模型跑分一次性赢得。
- **去微操交互反转**：GrokBot 刻意弱化虚拟电脑画面与极客黑话，改为现实角色抽象；Harvey 同步观察到律师点开思考链路的频率持续下降。对非开发者而言，好界面重在帮用户判断“原地等还是放心去干别的事”。

</details>

## 下一步知识缺口

- 编译器、推理引擎、调度平台与云平台的专门产业图谱。
- 不同Agent在同任务、同质量标准下的总成本比较。

## 怎样继续积累

后续同类笔记加到本页，并注明能回答哪个具体问题。跨多个环节的材料选择一个主要位置，其他页面按需要关联；完整正文仍在原页维护，避免产生多份互不一致的版本。
