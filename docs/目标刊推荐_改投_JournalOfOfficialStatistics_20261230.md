# 阶段 3 · 目标刊推荐（R-06 改投三档，2026-12-30）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

> 对象：退稿处理车道 R-06（阶段3-B-捷克工作事故统计测量审计，round-027 捷克 ČSÚ 工作事故与 DPN 2015 至 2025 统计测量审计，现稿 Manuscript_draft_v0.6.md，SHA-256 9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254）
> 原投与退稿：Journal of Public Health（JPH，牛津大学出版社，SCIE 与 SSCI，JCR Q1 PEOH 96/443，2025 JIF 3.5，2025 医学 4 区，2026-12-29 记录），稿号 JPH-26-2273，2026-12-30 19:47 编辑初筛直接退稿，未送外审。退稿原话：We have read it carefully but unfortunately it does not score quite highly enough on our main criteria (scientific originality and global impact, and implication for public health practice) for acceptance. We receive many more papers than we are able to publish.
> 依据：质量标准.md 第六节、00_运行手册.md 第十节与第十二节、退稿返修意见库.md（G 类兼 A 类与 C 类）、退稿处理记录_R-06_20261230.md、论文逻辑与AI使用自检_20261230.md、2026-12-28 至 2026-12-30 用户令。新版手册已读（2026-12-30）已完成，见退稿处理车道进度.md 对应条目。
> 数据截止：2026-12-30 22:05（北京时间）。在投锁快照 `_ops/submission-locks.json` updated 2026-12-30T22:00:40，SHA-256 933d4b91dddd6963d86742817934ea413216832fed8a038d7ffef026bed0b5ff，共 83 条，locked 69，released 14。投稿台账 1,576 行。复核脚本 `论文流水线/_src/round027_czech/stage3/retreat_r06/r06_lock_ledger_scan.py`，快照 `r06_lock_ledger_check_20261230.json`。

## 一、退稿根因与本次选刊校正

- 根因：编辑初筛直接拒，未送外审，归入退稿返修意见库 G 类第 6 例，兼 A 类（scientific originality and global impact 未达门槛）与 C 类（implication for public health practice 与读者群优先级）。非 B 类（编辑未提证据不足），非 D 类（无外审意见），非 E 类（无体例退回），非 F 类（无匿名或技术退回）。
- 编辑三条主标准对应的问题：其一，单一国家统计体系的测量审计，对综合性公共卫生刊读者而言全球影响不足。其二，稿件给监测使用者与统计机构的用途，未直接转化为公共卫生实践意义。其三，JPH 收稿量远大于发表量，初筛优先淘汰 global impact 弱者。
- 本次选刊据此做三项校正。第一，读者群优先级单列一栏，先判断读者是否直接用官方统计的测量、口径、修订与跨源一致性，目标改为官方统计方法读者、应用统计读者与公共卫生数据使用者。第二，取 0 APC 订阅或由主办机构承担出版费的期刊，降低后续成本。第三，把“不看重 novelty 或 impact、只看科学性与技术有效性”的 Medicine 作为高录用率保底，同时补独立外部证据。
- 与上一稿的差异：原 2026-12-29 目标刊推荐以 JPH 为首选，只核了 JPH 的 scope 与 8 条自引，未评估读者群优先级与统计机构读者，也未把官方统计方法刊纳入候选。本次候选扩展到 Journal of Official Statistics 与 Journal of Applied Statistics，并把 Workplace Health & Safety 因生成式 AI 禁令明确排除。

## 二、在投锁与投稿台账复核（2026-12-30 22:05）

- 本稿 JPH 锁 state=released，released_at=2026-12-30T21:54:44。锁文件共 83 条，locked 69，released 14，与 22:00:40 更新一致。
- 三档候选在投锁均 0 条，均无本稿或他稿实际投稿记录：
  - Journal of Official Statistics：0 锁，台账 0 行。
  - Journal of Applied Statistics：0 锁，台账 0 行。
  - Medicine (Baltimore)：0 锁，台账 6 行字面命中，行号 1482、1497、1511、1526、1550、1576，均为其他稿件的备选或下一步计划文字，无本稿或他稿在投记录。
- 避免与 A 车道并行占用：A 车道 round-028 候选 2 已投 WORK: A Journal of Prevention, Assessment & Rehabilitation（SCIE，2025 医学 4 区，2026-12-30 二手，稿号 WOR-26-1516，已上锁）。A 车道 round-025 预留 Journal of Occupational Medicine and Toxicology（SCIE，Q2 2026 版，新锐 2026 医学 3 区，IF 3.2，2026-12-27 二手，APC 高），round-024 已排 BMC Public Health（SCIE，新锐 2026 医学 2 区，IF 4.4，2026-12-24 二手），R-01 预留 Injury Epidemiology（SCIE 与 SSCI，医学 3 区，IF 2.2，APC USD 2,390，2026-12-28 二手，SCIE 待核）。上述四刊当前未锁但已有占用，R-06 三档均不列，避免两条车道同刊并行。
- 锁文件中已锁的其余期刊全部排除，不做逐刊列举，清单以 `_ops/submission-locks.json` 与 `r06_lock_ledger_check_20261230.json` 为准。

## 三、三问比较（录用率、审稿速度、门槛，含 APC 与读者优先级、公卫实践意义）

| 期刊（收录与分区，来源日期） | 录用率 | 审稿速度 | 门槛与范围 | APC | 读者群优先级 | 公卫与职业健康实践意义 | 结论 |
|---|---|---|---|---|---|---|---|
| Journal of Official Statistics（SAGE 代表 Statistics Sweden 与挪威、芬兰统计局出版，ISSN 0282-423X，eISSN 2001-7367。SCIE，SAGE 官方期刊页 2026-12-30 列 SCIE 与 Scopus，维普另列 SSCI。JCR Q3，维普 2025 版。中科院 2025 数学 4 区，新锐 2026 数学 2 区，xuezhice 与 xueshu 2026-07-06 二手。非 Top，不在预警名单，xueshu 2026-07-06 二手。IF 1.0，5 年 1.5，SAGE 官方指标页 2026-12-30 直读） | 官方未公布，待核。LetPub 网友记“容易”，属二手口碑，不作正式录用率 | 官方未公布，待核。LetPub 网友记平均审稿大于 12 周或约稿。crushsci 2026-09-03 列 5 篇样本 144 至 358 天。SCB 官方 2025-09-22 记每篇由 4 位专家评审 | 研究论文、研究札记、评论、读者来信。指南要求 double-anonymized，至少 2 位外审，不允许作者推荐审稿人，Cover Letter 重要。不使用脚注与尾注，不用斜体或加粗强调，Chicago Manual of Style 作者年份制，期刊名斜体，参考文献置于附录后。范围直接覆盖官方统计生产的质量、定义变化、数据处理与数据发布 | 0 APC（SAGE 指南 2026-12-30 直读：由 Statistics Sweden 承担出版费。SCB 2025-09-22：投稿、评审、发表均不收费） | 高。读者为统计机构、高校、企业与研究机构中从事调查方法与官方统计生产的研究者与实务者，正是测量审计的直接使用者 | 高。直接服务官方工作事故统计的质量评估、修订日志、定义与分母披露，对统计机构与监测数据使用者有直接实践用途 | 首选 |
| Journal of Applied Statistics（Taylor & Francis，Routledge，ISSN 0266-4763，eISSN 1360-0532。SCIE，Scopus。JCR Q3 STATISTICS & PROBABILITY 100/170，ablesci 与 xueshu 2026-06-17 二手。中科院 2025 数学 4 区，新锐 2026 数学 4 区，xuezhice 2026-10-10 二手。非 Top，2020 至 2026 无预警，xuezhice 2026。IF 1.1，2025） | 14%（T&F 官网 Journal metrics 2026-12-30 直读） | 首决平均 9 天，外审后首次决定平均 101 天，接受到上线平均 21 天（T&F 官网 2026-12-30 直读） | 面向真实数据统计问题的应用统计方法与严谨应用，含医学、社会科学、工程、数据科学等，明确欢迎由真实场景驱动的统计技术开发。摘要不超过 200 词且非结构式，正文不超过 20 页，关键词不超过 6 个，无严格排版要求 | 订阅路线 0 APC，可选 Open Select 约 GBP 1,788 或 USD 2,950，二手待核 | 中高。读者为应用统计学者与实务者，关心方法在真实数据上的严谨应用与推广价值 | 中。对官方统计质量的方法学意义清楚，但读者对职业健康政策与监测实践关注较弱 | 备选 |
| Medicine (Baltimore)（Wolters Kluwer 与 Lippincott Williams & Wilkins，ISSN 0025-7974，eISSN 1536-5964。SCIE，MEDLINE，PubMed Central，Scopus。JCR Q2 2024 MEDICINE, GENERAL & INTERNAL 113/336，2026-12-24 登记表二手。中科院 2025 医学 4 区，新锐 2026 医学 4 区，xuezhice 2026。非 Top，2020 年曾列高风险预警，2021、2023、2024、2025 及新锐 2026 均无预警，xuezhice 与 xueshu 2026-07-06。IF 2.0，2025 二手） | 约 53.2%（journalmetrics.org 2026-11-03 二手，登记表 2026-12-24） | 首决约 28 天，投稿到录用中位 110 天，区间 76 至 193 天（二手，登记表 2026-12-24） | 全文开放获取，Original Study、Narrative Review、Case Report、Study Protocol、Letter to the Editor。scope 明列 Public Health，审查强调科学、技术与伦理有效性，明确“Novelty or potential for impact are not considered”。公开数据集分析须有独立证据支持主发现，观察性研究按 STROBE 报告，须 ORCID 与数据可得性声明 | APC USD 2,250，Original Study，Ovid 官方 Instructions 2026-12-30 直读 | 中低。读者为综合医学与公共卫生专业人员，面广但非官方统计或监测方法核心读者 | 中。Public Health 在 scope 内，监测数据质量对实践有用，但需把独立证据与实践含义写足 | 保底 |
| Workplace Health & Safety（SAGE，AAOHN 官方刊，ISSN 2165-0799，eISSN 2165-0969。SCIE 与 SSCI，TKPapers 二手。2025 医学 4 区护理，新锐 2026 医学 3 区，2026-12-30 登记表二手。IF 2.2，2025 二手） | 第三方 TKPapers 记 35%，平均审稿约 4 个月，二手待核 | 官方未公布，第三方约 4 个月，二手待核 | 职业健康护理实践导向，Original Research 须含 Application to Practice 结构摘要与 150 词实践框。官方作者指南 2026-12-30 直读写明 Use of generative AI is not permitted | 官方作者指南 2026-12-30 直读：投稿与发表不收费，OA 可选 | 中。读者为职业健康护士与职业健康实务者 | 中。可写实践含义，但测量审计方法不是其核心读者关切 | 排除，生成式 AI 禁令与现稿 AI 使用记录冲突 |
| Journal of Public Health（牛津大学出版社，SCIE 与 SSCI，JCR Q1 PEOH 96/443，2025 JIF 3.5，2025 医学 4 区，2026-12-29 记录） | 第三方记 12%，待核 | 首决中位 8 天（官方 2025） | 强调 scientific originality and global impact 与 implication for public health practice | 订阅 0 APC | 高但门槛高 | 2026-12-30 已退稿 | 排除，原投刊，不再投 |
| Occupational and Environmental Medicine（BMJ，SCIE，JCR 分区待核，2026-12-27 记录，IF 待核） | 官方未公布，待核 | 待核 | 职业医学临床与暴露读者导向 | 订阅 0 APC，待核 | 中低 | 2026-12-28 退稿 THOR 测量审计，2026-12-30 退稿韩国测量审计 | 排除，连续退稿同类稿 |
| Journal of Occupational and Environmental Medicine（Wolters Kluwer，SCIE，JCR Q4 PEOH 343/445，IF 1.40，2025 二手，2026-12-27 记录） | 官方未公布，待核 | 待核 | 职业与环境医学临床读者导向 | 订阅 0 APC，二手 | 低 | 2026-12-29 以读者优先级不足退稿 R-05 | 排除，reader priority 教训 |
| Safety Science（Elsevier，SCIE，新锐 2026 工程技术 2 区，IF 6.2，2026-12-24 记录） | 约 50%，二手 | 约 3.1 个月，二手 | 安全科学综合刊 | 订阅 0 APC | 中 | 2026-12-29 以 novelty 不足与 premature 退稿 R-03 | 排除，近期同类稿退稿 |

- 比较结论：按 2026-12-28 至 2026-12-30 用户令的三问与 0 APC 优先，并叠加 R-05 与 R-06 的 reader priority 教训，排三档。Journal of Official Statistics 为 0 APC，scope 与读者直指官方统计生产质量与统计机构，最贴合测量审计，列首选。Journal of Applied Statistics 同为 0 APC，接受应用统计与真实数据问题，审稿首决 9 天，但录用率 14% 且读者以统计方法为主，列备选。Medicine 录用率约 53.2%，首决约 28 天，scope 含 Public Health 且明示不看 novelty 与 impact，但读者面广、APC USD 2,250 且须独立证据，列保底。

## 四、首选 Journal of Official Statistics 的 Aims & Scope 原文逐条对照

官方 SAGE 期刊描述与 SAGE 投稿指南 2026-12-30 直读原文：

> The Journal of Official Statistics (JOS) is a quarterly peer-reviewed open access scientific journal published by Sage on behalf of Statistics Sweden in cooperation with Statistics Norway and Statistics Finland. JOS publishes research articles on survey methodology and other aspects of production of official statistics. The intended readers are researchers and practitioners in academia, government, business or research organisations with an interest in survey methodology and production of official statistics.
> Articles on the following topics are included: methodologies and policies for the collection, processing, and analysis of data and the presentation and dissemination of statistics, based on traditional surveys, censuses, registers, or new and emerging types of data sources. Articles may present theoretical and methodological contributions, relevant applications of existing methods, comparisons of different methods, or authoritative reviews. Such topics include: survey design, questionnaire design and evaluation, measurement error, estimation and inference, data collection, analytical uses of data, computer intensive methods, imputation, index methodology, time series analysis, quality aspects of official statistics production, confidentiality, total survey error, systems and architectures for statistical production, the role of statistics in today's society, the relationships between producers, users, and respondents, evaluation and identification of statistical needs.

| 对照维度 | JOS 原文条文 | 现稿 v0.6 对应位置与内容 | 升级稿 v1 要补的适配 |
|---|---|---|---|
| 研究问题与主题 | quality aspects of official statistics production。methodologies and policies for the collection, processing, and analysis of data and the presentation and dissemination of statistics | 题名 L1、Abstract L9 至 L17、Introduction L21 至 L27：捷克 2015 至 2025 年工作事故统计的计数、被保险人数、分母清洗、跨版修订、两种率定义与 ESAW 差距审计 | 题名与引言把问题落在官方工作事故统计的质量、定义变化、分母口径与跨源修订，突出对官方统计生产与数据使用的意义，淡化公共卫生监测的泛化表述 |
| 研究对象与数据 | traditional surveys, censuses, registers, or new and emerging types of data sources | 13 件公开官方汇总文件，含 ČSÚ 与 SÚIP 年度报告、ČSSZ 活动报告与统计指标、MPSV 分析、Eurostat ESAW hsw_n2_01、hsw_n2_02、hsw_mi01 | 在 Methods 明确这些是 register 与 administrative data 衍生的官方统计输出，写清官方生产链条中谁产生分子、谁产生分母、谁发布 |
| 方法 | relevant applications of existing methods，comparisons of different methods，analytical uses of data，measurement error | A1 至 A8 审计程序：逐格复算、2024 至 2025 变化的对数分解与反事实率、DPP 分母上界、120 格跨版比较、五源死亡数核对、ESAW 三因子恒等分解、部门与规模闭合检查、八组敏感性 | 将 A1 至 A8 提升为可迁移的官方统计质量审计框架，补充修订与断点识别的方法学表述，增加形式化恒等式与边界说明，明确与 JOS 已发表 discontinuity、coverage error、consistency-in-aggregation 方法的关系 |
| 结论与用途 | quality aspects of official statistics production，evaluation and identification of statistical needs，presentation and dissemination of statistics | Results L51 至 L83，Discussion L89 至 L107，Conclusions L111：2014 至 2025 率升源于分母下降 1.22%，DPP 清洗给分母口径断点，2023 年死亡数 78 改 77，904 是大于 3 天口径，ESAW 2023 低于全国率 24.09% | 结论改为给统计机构与数据使用者的读数规则与发布建议，包括修订日志、双分母披露、口径版本注记、跨源差异桥接表。公卫与政策含义集中写一处，不写成公共卫生倡议 |
| 读者 | researchers and practitioners in academia, government, business or research organisations with an interest in survey methodology and production of official statistics | 现稿读者默认公共卫生与流行病学 | 新增面向统计机构方法部门与官方统计使用者的实践含义段，并在 Cover Letter 说明为何 JOS 读者关心国家工作事故统计的定义变化与口径断点 |

- 范围结论：五个维度均可直接对应 JOS 原文，尤其是 quality aspects of official statistics production、measurement error、analytical uses of data 与 registers 四条文。风险在于现稿目前按公共卫生流行病学写法，必须按 JOS 官方统计方法刊重写，不得原稿换刊照投。

## 五、首选 Journal of Official Statistics 的硬项与现稿差距

现稿基线（2026-12-30 核验）：Manuscript_draft_v0.6.md，210 行，34,789 字节，SHA-256 9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254，正文约 2,980 词（Introduction 298、Methods 566、Results 1,183、Discussion 829、Conclusions 104，脚本分词口径），摘要 211 词（含标题），20 条参考文献，2 个表，2 幅图，作者仅 the sole author 1 人。

| 编号 | JOS 硬项（官方指南 2026-12-30 直读，旧版图书馆转载作参考） | 现稿 v0.6 现状 | 升级动作（第③步 v1） |
|---|---|---|---|
| 1 | 开放获取，0 APC，Statistics Sweden 承担出版费 | 现稿无费用问题 | 选开放获取，无需作者付款，无需 APC 确认 |
| 2 | double-anonymized，正文匿名，另交单独 Title Page。至少 2 位外审，不允许作者推荐审稿人 | 现稿正文首页含作者姓名、单位、邮箱与 ORCID | 生成匿名主稿与单独 Title Page，正文、致谢、文件属性全部去身份 |
| 3 | 稿件类型为 research article，另有 research note、comment、letter、book review | 现稿是完整测量审计论文，接近 research article | 按 research article 投，不按 short note 投 |
| 4 | 题名、短题名、摘要、关键词随文提供。旧版指南记摘要最多 150 词且不放引文，关键词 3 至 6 个，现行 SAGE 页面未列字数上限 | 现稿摘要 211 词，含四段标题，超过旧版 150 词 | 重写单段非结构摘要，目标不超过 150 词，删引文，关键词 3 至 6 个 |
| 5 | Chicago Manual of Style 作者年份制，期刊名斜体，参考文献置于附录后。正文用 Subsection X.x，不用 Section X.x | 现稿用 Vancouver 编号，20 条，含 JPH 自引 3 条 | 全文改 Chicago 作者年份制，去 JPH 自引，补 5 条 JOS 本刊自引并实质引用，总文献约 25 条 |
| 6 | 不使用脚注与尾注，不用斜体或加粗强调 | 现稿无脚注，正文有加粗小节标题与强调 | 去强调性加粗与斜体，保留标题层级，小节引用改 Subsection X.x |
| 7 | 图在线彩印、纸版黑白，图注不写颜色词，图需黑白可辨 | 现稿 Figure 1 与 Figure 2 为彩色 PNG | 重出黑白可辨图件，改图注去颜色词，600 dpi，补充灰度或纹理区分 |
| 8 | 补充材料可为 PDF、Word、PNG，不接受 LaTeX 表格 | 现有 Supplementary_Tables_S1_S6_Czech_v06.md | 转成 Word 或 PDF 补充文件，编号与正文引用一致，保留冻结源哈希 |
| 9 | 研究数据政策：鼓励公开数据仓库并写 Data availability 声明，要求引用数据 | 现稿有 Data availability 与 GitHub 仓库链接 | 保留公开仓库并补数据引用与冻结哈希，补仓库与稿件版本一致性 |
| 10 | 通讯作者 ORCID 必填，提交系统采集 | 现稿有 ORCID，但作者块为单作者 | 作者块改 the sole author 第一作者，a co-author named in earlier versions 只挂通讯作者，通讯邮箱 [corresponding-e-mail-redacted]，ORCID 保留 |
| 11 | AI 不得列为作者，按 SAGE 政策披露生成式 AI 使用 | 现稿 L47 与 L125 已披露 DeepSeek Harness 用于语言编辑与代码起草 | 保留并细化披露到 AI使用记录.md，按目标刊要求写清工具、用途与人工核验 |
| 12 | 篇幅：现行指南未列字数上限。按 JOS 同类型论文的深度，需补方法学框架与外部验证 | 正文约 2,980 词，方法学内容偏少，缺统计区间与外部对照的完整呈现 | 扩至约 5,000 至 6,500 词，新增审计框架、断点与修订分析方法、不确定性区间与外部对照，正文数字全部回链结果文件 |
| 13 | 研究伦理：如涉及人类受试者须写知情同意，本研究为公开汇总统计 | 现稿有伦理声明，使用公开汇总数据 | 保留伦理声明与公开汇总数据说明 |
| 14 | Cover Letter 重要，需说明为何适合 JOS。不接受推荐审稿人 | 现稿无 JOS 版 Cover Letter，现有 Cover Letter 为 JPH 版 | 新写 JOS Cover Letter，引 JOS scope 原文，说明官方统计质量贡献与读者契合，不写推荐审稿人 |

## 六、备选 Journal of Applied Statistics 的 scope 与硬项差距

官方 T&F About 页与 Journal metrics 2026-12-30 检索原文：

> Journal of Applied Statistics is a world-leading journal which provides a forum for communication among statisticians and practitioners for judicious application of statistical principles and innovations of statistical methodology motivated by current and important real-world examples across a wide range of disciplines, including, but not limited to: biological and biomedical sciences, business, economics, management and finance, computer science and information technology, data science, ecology, education, engineering, genetics and genomics, medicine and related disciplines, operations research, social sciences.
> The editorial policy is to publish rigorous, clear and accessible papers on methods developed for real-life statistical problems, and which are anticipated to have a broad scientific impact. Purely theoretical papers are avoided but those on theoretical developments which clearly exhibit concrete applied potential may be considered. Papers demonstrating creative development of statistical techniques based on a true challenge in a subject area are strongly encouraged.

- scope 对应：研究问题对应 “methods developed for real-life statistical problems”，数据对应 “real-world examples”，方法对应 “rigorous, clear and accessible papers on methods” 与 “creative development of statistical techniques based on a true challenge”。现稿的分解恒等式、反事实分母、跨版逐格核对与闭合检查属于真实数据上的统计方法应用，但需把方法贡献写清，避免被看作单国描述报告。

| 对照维度 | JAS 原文条文 | 现稿 v0.6 对应 | 升级稿适配 |
|---|---|---|---|
| 研究问题 | methods developed for real-life statistical problems | 官方工作事故统计的口径、分母、修订与跨源不一致测量 | 把问题写成真实官方统计数据中的定义变化、计数误差与断点识别 |
| 数据 | real-world examples across a wide range of disciplines，含 social sciences | 捷克官方年度报告、社会保险登记指标与 Eurostat ESAW 聚合数据 | 强调登记型与行政型官方数据，说明多源数据合并与外推边界 |
| 方法 | rigorous, clear and accessible papers on methods，creative development of statistical techniques based on a true challenge | 对数分解、反事实分母、120 格跨版核对、三因子恒等分解、闭合检查、八组敏感性 | 提炼可复用的审计与分解框架，补不确定性区间、变点或修订模型，与 JAS 已发表记录链接与变点文献对接 |
| 结论与影响 | broad scientific impact | 读数规则、修订时间线、ESAW 差距分解 | 写清方法可迁移到其他官方统计体系，给出统计机构与数据使用者的通用读数规则 |
| 读者 | statisticians and practitioners | 现稿默认公共卫生读者 | 改写为应用统计读者可读的方法叙事，减少公共卫生倡议表述 |

- 硬项（T&F 与第三方指南 2026-12-30 检索）：摘要不超过 200 词且非结构式，正文不超过 20 页，关键词不超过 6 个，无严格排版要求，须含摘要、作者单位、图、表、资助与参考文献。T&F 生成式 AI 政策允许在披露与作者负责前提下使用，AI 不得列为作者，不得用 AI 改图。订阅路线 0 APC，可选 Open Select。
- 差距：现稿摘要 211 词需压至 200 词内并去标题，正文约 2,980 词在 20 页内，关键词 5 个合规，Vancouver 参考文献需按 T&F 样式核改，图件需按 T&F 分辨率与格式复核，作者块需改双人署名。启用备选前需补方法学新意与外部验证，并把录用率仅 14% 计入风险。

## 七、保底 Medicine (Baltimore) 的 scope 与启用前提

官方 Ovid Instructions for Authors 2026-12-30 直读原文：

> Medicine® will publish original research across a broad scope of medical disciplines, including: ... Public Health ...
> The Medicine® review process emphasizes the scientific, technical and ethical validity of submissions. Novelty or potential for impact are not considered during the manuscript's evaluation or adjudication.
> Analyses of publicly available databases, including those accessible through registration or application, must be supported by independent evidence sufficient to test the main findings, such as data from a separate cohort or laboratory experiments. Submissions without independent evidence will not be considered for publication unless the journal's editors determine, on the basis of a documented assessment of the analysis's methodological rigour and the evidence supporting its conclusions, that the analysis is sufficiently robust to support those conclusions without independent evidence.

- scope 对应：Public Health 在明文列表内。研究问题对应职业伤害统计数据质量与监测口径，数据类型对应公开数据库二次分析，方法对应科学性与技术有效性审查。读者优先级中低，需靠 Public Health 与公共卫生数据使用来落位。

| 对照维度 | Medicine 原文条文 | 现稿 v0.6 对应 | 升级稿适配 |
|---|---|---|---|
| 研究问题 | original research across a broad scope of medical disciplines, including Public Health | 捷克工作事故统计与 DPN 分母的测量审计 | 强化公共卫生监测数据质量与职业伤害负担含义 |
| 数据 | publicly available databases | 13 件公开官方汇总文件与 3 个 Eurostat ESAW 数据集 | 明确公开数据来源、冻结哈希与可复核性，单列独立外部证据 |
| 方法 | scientific, technical and ethical validity | 逐格核对、分解、闭合检查与敏感性 | 报告规范按 STROBE，补独立外部验证与不确定性区间 |
| 结论与用途 | Novelty or potential for impact are not considered | 读数规则与实践建议 | 把结论写成公共卫生数据使用者可执行的读数与发布规则 |
| 读者 | 综合医学与公共卫生专业人员 | 现稿默认流行病学与公共卫生读者 | 保持公共卫生口吻，避免只对统计方法读者说话 |

- 硬项：Original Study 全文开放获取，APC USD 2,250。观察性研究按 STROBE 报告。公开数据集分析须有独立证据或编辑认定方法足够稳健。须数据可得性声明，通讯作者须 ORCID，AI 工具不得列为作者。首页与投稿系统作者信息采用 the sole author 第一作者与 a co-author named in earlier versions 通讯作者，通讯邮箱 [corresponding-e-mail-redacted]。
- 启用前提：必须补至少 1 项独立外部验证并写进 Methods 与 Discussion。可用的独立外部证据包括 Eurostat ESAW 与国别官方统计的跨源对照、与独立国家统计机构发布的年度修订记录对照、或与 ILO 或欧盟统计口径的外部基准比较。现稿已有 Eurostat ESAW 3 个数据集对照，但需把外部独立验证单列成节，写清外部数据与全国数据的独立性、差异分解与结论边界。未补足不启用。

## 八、落选与排除说明

- Workplace Health & Safety（SAGE，SCIE 与 SSCI，2025 医学 4 区，IF 2.2，2026-12-30 登记表二手）：官方 Author Guidelines 2026-12-30 直读写明 Use of generative AI is not permitted。本稿工作流已使用生成式 AI 辅助语言与代码并按新版手册如实记录，与该刊硬性政策冲突，故不列三档，不隐瞒 AI 使用。另有读者为职业健康护理实践者，测量审计读者契合度不足的问题。
- Journal of Public Health（OUP，SCIE 与 SSCI，JCR Q1 PEOH 96/443，IF 3.5，2025 医学 4 区，2026-12-29 记录）：本稿原投刊，2026-12-30 已退稿，不再投。
- Occupational and Environmental Medicine（BMJ，SCIE，分区与 IF 待核，2026-12-27 记录）：2026-12-28 退稿 oemed-2026-111691（THOR 测量审计），2026-12-30 退稿 oemed-2026-111700（韩国测量审计），连续退稿同类稿，不列。
- Journal of Occupational and Environmental Medicine（Wolters Kluwer，SCIE，JCR Q4 PEOH 343/445，IF 1.40，2025 二手，2026-12-27 记录）：2026-12-29 以 “not likely to be a high priority for the majority of JOEM readers” 退稿 R-05，reader priority 不匹配，不列。
- Safety Science（Elsevier，SCIE，新锐 2026 工程技术 2 区，IF 6.2，2026-12-24 记录）：2026-12-29 以 lack of sufficient novelty 与 too premature 退稿 R-03，近期同类稿退稿，不列。
- Journal of Occupational Medicine and Toxicology（BMC，SCIE，Q2 2026 版，新锐 2026 医学 3 区，IF 3.2，2026-12-27 记录，APC 高）：A 车道 round-025 已预留，不列。
- BMC Public Health（BMC，SCIE，新锐 2026 医学 2 区，IF 4.4，2026-12-24 记录，APC USD 3,450）：A 车道 round-024 已排，不列。
- Injury Epidemiology（BMC，SCIE 与 SSCI，医学 3 区，IF 2.2，APC USD 2,390，2026-12-28 记录，SCIE 待核）：R-01 已预留且 Springer Nature 门户不稳定，不列。
- WORK: A Journal of Prevention, Assessment & Rehabilitation（SAGE，SCIE，2025 医学 4 区，IF 1.6，2026-12-30 记录）：A 车道 round-028 已投并上锁 WOR-26-1516，不列。
- European Journal of Public Health（OUP，SCIE 与 SSCI，JCR Q1 PEOH 46/443，IF 5.2，2026 二手）：Q1 高门槛，综合性公共卫生刊对单一国家测量审计的 global impact 风险与 JPH 同类，不列。
- Journal of Public Health Management and Practice（Wolters Kluwer，SSCI 非 SCIE，WOS 3 区，新锐 2026 医学 4 区，IF 1.9，2026-12-30 记录）：非 SCIE，按 2026-12-28 SCI(E) 优先令不列三档。
- Population Health Metrics（BMC，SSCI 非 SCIE，IF 3.3，APC USD 2,890，2026-12-30 直读）：非 SCIE 且 APC 高，不列。
- Archives of Environmental & Occupational Health（Taylor & Francis，SCIE，2025 医学 4 区，IF 1.2，2026-12-18 记录）：录用率约 9%，外审后首次决定 204 天，门槛与周期均差，不列。
- Journal of Public Health (Heidelberg)（Springer，ESCI 非 JCR 收录，2026-06-17 记录）：ESCI-only 不投，排除。
- 中文期刊第一作者身份核实：本稿改投方向为 SCI(E) 英文期刊，不投中文核心，按 2026-12-28 用户令中文核心暂停至基金号，中文刊一作身份核实不适用。
- 锁文件中已锁的其余期刊与 lock 中的 69 条锁定稿件对应的期刊全部排除，以锁文件为准，不在正文逐刊展开。

## 九、本刊自引核验（三刊均不少于 3 条）

核验方法：Crossref 期刊端点按主题检索候选，PubMed esummary 与 Crossref 逐条核对题名、作者、卷期页与 DOI，`cite_batch` 与 `cite_verify` 核验 DOI，`retraction_check` 逐条查撤稿与更正通知。`retraction_watch` 批量检查中 2 条未分类，已用 `retraction_check` 逐条查询为 clear。clear 仅表示 Crossref 无登记更新通知，不等同于有效性证明。全部候选均在 2020 至 2026 年，处于近 5 年窗口或接近窗口。

### 9.1 Journal of Official Statistics 本刊自引 5 条

| 序号 | 文献（Chicago 作者年份制格式） | DOI | 卷期页 | 与本稿的关系与计划引用位置 |
|---|---|---|---|---|
| 1 | Ballerini, V., M. Di Zio, B. Liseo, and S. Toti. 2025. “Combining Administrative and Survey Data to Correct Coverage Errors in Register-Based Statistics: A Bayesian Approach.” Journal of Official Statistics 41 (2): 598–618. | 10.1177/0282423X241312739 | 41(2):598–618 | 行政数据与登记统计的覆盖误差修正，用于 Introduction 与 Discussion 说明登记型官方统计的覆盖与分母误差 |
| 2 | Smith, P. A., J. van den Brakel, and G. Horsfield. 2024. “Estimation of Discontinuities from the Introduction of Tablet Based Data Collection on the International Passenger Survey.” Journal of Official Statistics 40 (4): 748–782. | 10.1177/0282423X241275836 | 40(4):748–782 | 数据采集方式变更导致的时间序列断点估计，用于 Methods 与 Discussion 说明定义变化与口径断点的识别 |
| 3 | Balk, B. M. 2025. “Martini Indices, Fisher Indices, and Consistency-in-Aggregation.” Journal of Official Statistics 41 (1): 60–72. | 10.1177/0282423X241284892 | 41(1):60–72 | 汇总一致性与指数可加性，用于 Methods 与 Results 的部门、规模闭合检查与聚合一致性论述 |
| 4 | Scholtus, S. 2025. “The Unknown Future of Statistical Data Editing: Some Imputations.” Journal of Official Statistics 41 (3): 901–911. | 10.1177/0282423X251333718 | 41(3):901–911 | 统计数据处理与编辑，用于 Discussion 说明修订、编辑与公开版本差异 |
| 5 | Gootzen, Y. A. P. M., A. van Delden, and P. J. H. Daas. 2026. “A Framework for Using Metadata to Combine Data Sets in Official Statistics.” Journal of Official Statistics. Epub 2026-10-12. | 10.1177/0282423X261487527 | Online first | 元数据框架与多源数据合并，用于 Methods 与 Discussion 说明跨源组合与定义记录 |

- 核验记录：5 条 cite_verify 均 ok，cite_batch 全部 ok，retraction_check 5 条 clear。5 条均为 Journal of Official Statistics 本刊、2024 至 2026 年、直接覆盖登记统计覆盖误差、断点识别、汇总一致、数据编辑与元数据整合。v1 拟至少 3 条实质进入正文，替换 v0.6 中的 JPH 自引 3 条。

### 9.2 Journal of Applied Statistics 本刊自引 3 条

| 序号 | 文献 | DOI | 卷期页 | 与本稿的关系与计划引用位置 |
|---|---|---|---|---|
| 1 | Xu, H., X. Li, and S. Grannis. 2022. “A Simple Two-Step Procedure Using the Fellegi–Sunter Model for Frequency-Based Record Linkage.” Journal of Applied Statistics 49 (11): 2789–2804. | 10.1080/02664763.2021.1922615 | 49(11):2789–2804 | 记录链接与跨源匹配，用于 Methods 与 Discussion 说明跨源逐格核对与记录匹配误差 |
| 2 | Diop, M. L., and W. Kengne. 2024. “Epidemic Change-Point Detection in General Integer-Valued Time Series.” Journal of Applied Statistics 51 (6): 1131–1150. | 10.1080/02664763.2023.2179567 | 51(6):1131–1150 | 整数值时间序列的变点检测，用于 Discussion 说明定义断点与序列不连续的方法学 |
| 3 | Yang, Y., C. Vu, C. J. Potgieter, X. Wang, and A. Kamata. 2026. “Inference for Error-Prone Count Data: Estimation under a Binomial Convolution Framework.” Journal of Applied Statistics. Epub 2026-03-20, 1–22. | 10.1080/02664763.2026.2646574 | Online first:1–22 | 易错计数数据的推断，用于 Discussion 说明报告误差与计数可靠性边界 |

- 核验记录：3 条 cite_verify 均 ok，cite_batch ok，retraction_check 3 条 clear。3 条均为 JAS 本刊、2022 至 2026 年、与跨源匹配、变点检测、易错计数直接相关，满足不少于 3 条门槛。备选启用时至少 3 条全部实质引用。

### 9.3 Medicine (Baltimore) 本刊自引 3 条

| 序号 | 文献 | DOI | 卷期页 | 与本稿的关系与计划引用位置 |
|---|---|---|---|---|
| 1 | Dagnaw, M., M. Indracanti, Y. Kinfe, S. H. Priya, and S. M. Arage. 2026. “Assessment of Occupational Injury and Associated Factors among Awash Wine Beverage Factory Workers in Addis Ababa, Ethiopia.” Medicine (Baltimore) 105 (26): e49423. | 10.1097/MD.0000000000049423 | 105(26):e49423 | 工厂工人职业伤害发生与相关因素，用于 Introduction 与 Discussion 说明职业伤害统计依赖报告与调查口径 |
| 2 | Hsieh, C. M., S. Chen, T. T. Peng, P. H. Chen, A. Chen, and C. J. Chen. 2024. “The Relationship between Workplace Justice and Self-Evaluated Nonfatal Occupational Accidents among Healthcare Employees in Taiwan: An Observational Study.” Medicine (Baltimore) 103 (32): e39215. | 10.1097/MD.0000000000039215 | 103(32):e39215 | 自评非致死职业事故与工作场所因素，用于 Discussion 说明自报口径与登记口径的差异 |
| 3 | Tsai, Y. C., N. C. Wu, H. C. Su, C. C. Hsu, H. R. Guo, and K. T. Chen. 2020. “Differences in Injury and Trauma Management between Migrant Workers and Citizens.” Medicine (Baltimore) 99 (31): e21553. | 10.1097/MD.0000000000021553 | 99(31):e21553 | 外来务工者与本地工人伤害管理差异，用于 Discussion 说明覆盖人群与分母范围差异 |

- 核验记录：3 条 cite_verify 均 ok，cite_batch ok，retraction_check 3 条 clear。3 条均为 Medicine 本刊，2020 至 2026 年，与职业伤害发生、自报事故与覆盖人群相关。相关性中等，满足数量门槛，启用保底时须实质引用，不硬凑。

## 十、三档推荐总表与排序说明

| 档位 | 期刊 | 收录与分区（来源日期） | IF | 录用率与周期 | APC | 档位理由 |
|---|---|---|---|---|---|---|
| 首选 | Journal of Official Statistics | SCIE，SCIE 与 Scopus，维普另列 SSCI。JCR Q3，维普 2025。中科院 2025 数学 4 区，新锐 2026 数学 2 区，2026-07-06 二手。非 Top，不在预警名单。SAGE 官方 2026-12-30 | 1.0，5 年 1.5，SAGE 官方 2026-12-30 | 录用率官方未公布，LetPub 网友记容易。官方未公布周期，第三方记大于 12 周，5 篇样本 144 至 358 天 | 0 APC，Statistics Sweden 承担 | 0 APC，scope 直指官方统计生产质量与定义变化，读者为统计机构与官方统计方法研究者，读者优先级最高。风险为审稿偏慢，需从公共卫生写法转为官方统计方法写法 |
| 备选 | Journal of Applied Statistics | SCIE，JCR Q3 STATISTICS & PROBABILITY 100/170，2026-06-17 二手。中科院 2025 数学 4 区，新锐 2026 数学 4 区。非 Top，无预警。T&F 官方 2026-12-30 | 1.1，2025 | 录用率 14%，官方。首决 9 天，外审后首决 101 天，接受至上线 21 天，官方 | 订阅 0 APC，Open Select 可选 | 0 APC，应用统计真实问题导向，方法学维度与现稿的分解与闭合检查契合，首决快。录用率 14% 偏低，需补方法学新意与外部验证 |
| 保底 | Medicine (Baltimore) | SCIE，JCR Q2 2024 MEDICINE, GENERAL & INTERNAL 113/336，2026-12-24 二手。中科院 2025 医学 4 区，新锐 2026 医学 4 区。非 Top，2021 年后无预警。Ovid 官方 2026-12-30 | 2.0，2025 二手 | 约 53.2%，首决约 28 天，投稿到录用中位 110 天，二手 | APC USD 2,250，Ovid 官方 | 录用率最高，周期快，scope 含 Public Health 且不看 novelty 与 impact，能直接化解 JPH 退稿理由。读者优先级中低，APC 高，启用须补独立外部验证 |

- 排序说明：按 2026-12-30 用户令的 SCI(E) 优先、低门槛冲刺与优先无 APC，结合 R-05 与 R-06 的 reader priority 教训排序。Journal of Official Statistics 与 Journal of Applied Statistics 均为 0 APC 订阅或主办方承担，First 优先选读者与 scope 最直接的 JOS。JAS 作为方法学后备，录用率 14% 低于 JOS 的可能口径且非核心读者，列备选。Medicine 录用率最高、周期快、明确 Public Health 且不看 novelty 与 impact，是退路，但 APC USD 2,250 且读者面广，列保底。三档只按顺序启用，同一时间只投一家，不构成一稿多投。

## 十一、下一步（第③步按首选 JOS 标准做实质升级与英文稿 v1）

1. 以 Manuscript_draft_v0.6.md（SHA-256 9fc52290…）为基线，按 JOS 官方统计方法刊重写 Manuscript_en_v1_JOS.md。题名、摘要、引言、讨论与结论全面改为官方统计生产质量、定义变化、分母口径、修订与跨源一致性口径。摘要改单段非结构，目标不超过 150 词，关键词 3 至 6 个。
2. 实质内容升级不少于三类：把 A1 至 A8 审计程序写成可迁移的官方统计质量审计框架，补形式化分解恒等式与适用边界。补外部独立验证，至少 1 项外部官方参照与现稿 ESAW 对照分离呈现。补不少于 3 项稳健性与敏感性分析，含小计数区间、定义敏感性、剔除异常年份或国家、替代分母与修订情景，并报告不确定性区间。创新性实质自评目标不低于 36/40。
3. 按 JOS 体例改引文为 Chicago 作者年份制，删 3 条 JPH 自引，补 5 条 JOS 本刊自引中至少 3 条实质进入正文，补官方统计质量、修订、断点与元数据文献，总文献约 25 条。文档格式按 JOS 指南转换，去脚注尾注与强调性斜体加粗，小节引用用 Subsection X.x，图件重出为黑白可辨 600 dpi，补充材料转 PDF 或 Word。
4. 作者块改 the sole author 第一作者，a co-author named in earlier versions 只挂通讯作者，通讯邮箱 [corresponding-e-mail-redacted]，不列第二作者，双匿名主稿与单独 Title Page。
5. 按 2026-12-30 新版手册在阶段 3 目录创建并维护 `论证链自检.md` 与 `AI使用记录.md`，把本次选刊读者优先级与 JPH 退稿教训写进论证链自检。
6. 重跑全链门禁：数字对账 0 失败，STROBE 清单不低于 95%（若保留作报告规范），门 A 逐页目检，门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，门 C，writing-gate 防御性命中 0 与 AI 腔 0，paper_quality_gate PASS，公开仓库匿名回读一致，随后组装投稿包与阶段 6 就绪检查记录并提交。
7. 本次只完成第②步三问定刊，未改 Manuscript_draft_v0.6.md、其他稿件、原始数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。
