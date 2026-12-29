# 对抗自审记录（Gate B v1）· 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计

> 日期：2026-12-29 ｜ 候选：round-027 候选 3（P2，捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计）｜ 目标刊：Journal of Public Health（JPH，Original Paper）｜ 起点稿：`Manuscript_draft_v0.2.md`（34,297 字节，SHA-256 `18045f8ef399edb5db4f1c9148f0e7e6ffd6cffd98b12471fb2457a8a3301a6b`）与 `STROBE_checklist_en_v2_Czech.md`（11,376 字节，SHA-256 `345a9885c18988be38da9213d5495ccf2acf12545c8c74e6036186f3912055c8`）｜ 结束状态：五家独立作答，四家 P0 none 且 P0_REMAINS no，Ling 唯一 P0（称参考文献 4–10 列 AI 为作者）经核查为模型事实性错误，裁决不成立，P0 清零成立。P1 逐条裁决后 v0.3 已修订，待门 B v2 复评确认。

## 一、投稿入口复测

- 2026-12-29 20:16 本地单次复测（HEAD，无重试）：Springer Nature 六入口（submission.springernature.com、submission.nature.com、link.springer.com/journal/10694、www.springernature.com、bmcpublichealth.biomedcentral.com、jomtjournal.biomedcentral.com）均 HTTP 503（0.21 至 0.32 秒，外部故障未缓解，按不无限重试原则未多路径空转）。Frontiers 期刊页 HTTP 200（1.17 秒）。ScholarOne 的 bmjopen、oemed、jpubh、sjweh 四入口均 HTTP 200（0.63 至 0.64 秒）。JPH 投稿入口 mc.manuscriptcentral.com/oup/jph HTTP 200（0.67 秒），academic.oup.com/jpubhealth HTTP 403（0.68 秒，Cloudflare）。OEM 三页 oem.bmj.com、/pages/about/、/pages/authors/ 均 HTTP 403（0.60、0.64、15.26 秒）。结果存 `portal_retest_stage3_cz_round_20261229_2016.json`（3,844 字节）。未投稿，未上锁，未推飞书。

## 二、门 B v1 设计

- 以 v0.2 与 STROBE v2 为对象，未改 v0.2 稿件。新建 `_src/round027_czech/stage3/build_gateB_prompt_cz_v1.py`，生成五份独立 prompt，含 JPH 收录与分区与周期与 APC 信息、Aims & Scope 四段原文、Original Paper 硬项（2,000 至 3,000 词、≤4 表图、STROBE、单匿名、AI 披露、"Methodological virtuosity" 警示）、研究摘要、门禁证据、角色分工与四问。五份 prompt 分别 66,364、65,207、67,701、64,137、64,475 字符，身份串断言 0 命中。元数据 `gateB_cz_v1_prompts_meta.json`。调用脚本 `run_gateB_vendor_cz.py`（从 `~/.dsh/.credentials.yaml` 读密钥，不落盘不打印）与并行启动器 `run_gateB_cz_v1_all.py`。
- 五家不同厂商独立作答，均 `ok=true` 且 `finish_reason=stop`。原始回复、文本与 prompt 均存阶段 3 目录，汇总元数据 `gateB_cz_v1_meta.json`。

| 键 | 厂商与角色 | 模型 | 耗时秒 | 文本字符 | 文本 SHA-256 前 16 位 | prompt SHA-256 前 16 位 |
|---|---|---|---:|---:|---|---|
| deepseek | DeepSeek，对抗审稿 | deepseek-v4-pro | 287.1 | 13,063 | c2de03b32ba34345 | 9a201fc2a0818413 |
| kimi | Moonshot，独立对抗 | Pro/moonshotai/Kimi-K2.6（SiliconFlow） | 501.1 | 13,319 | f060e9ca5918e6f9 | cc4803ff60e6796a |
| glm | 智谱，复核审稿 | zai-org/GLM-5.3（SiliconFlow） | 740.3 | 14,645 | ddc7134b962c3f54 | 1c0dca94f8676763 |
| ling | inclusionAI，快速独立 | inclusionAI/Ling-flash-2.0（SiliconFlow） | 38.1 | 8,515 | 3efcf4c259f94871 | 58d18c8b8878d515 |
| qwen | 阿里巴巴，独立对抗 | Qwen/Qwen3.6-35B-A3B（SiliconFlow） | 80.1 | 7,179 | 68c262b821adde03 | 9c6b49d46d1cf171 |

- 角色分工：DeepSeek 为对抗角色，专找漏洞并反驳主结论，Kimi 与 Qwen 为独立对抗，GLM 为复核角色，逐项复算数字、对账与引用，Ling 为快速独立复核。五家互不引用，独立作答四问并列出 P0/P1/P2。

## 三、五家独立结论汇总

| 厂商 | 总体建议 | P0 | P0_REMAINS | P1 条数 | P2 条数 | 投稿适配判断 |
|---|---|---|---:|---:|---:|---|
| deepseek | Major revision | none | no | 3 | 6 | borderline，修复后 likely fit |
| kimi | Major revision | none | no | 5 | 6 | borderline fit |
| glm | Minor revision | none | no | 3 | 11 | clear fit |
| ling | Major revision | 1（称参考文献 4–10 列 AI 作者，经裁决不成立） | yes（不成立） | 2 | 2 | borderline fit |
| qwen | Minor revision | none | no | 2 | 3 | clear fit |

- 四问要点：五家一致认为贡献是一份可复现的逐格测量审计，量化了 2024 至 2025 年全部事故率 +0.98% 的分母主导（事故 -0.25%、保险人 -1.22%、对数效应 -0.00254 与 +0.01225 与净 +0.00971、反事实 917.2 与 930.9）、DPP 清洗的算术影响（958,918 年末登记、分母 5,723.7 千、+20.13%、765.5、+21.30%）、2023 年死亡 78 至 77 跨源修订（SÚIP 77 为 74+3 与 ČSÚ 2025 为 73+4、Eurostat 仍 78、2024 年 70 五源一致）、报告 904 对全口径 928.53 的 2.73% 差、ESAW 2023 年 676.8 对 891.56 的 -24.09% 三因子乘积 0.6144×1.3583×0.9096=0.7591 及死亡方向相反（+25.93% 与 +45.58%），明显强于把 +0.98% 读成风险上升、把 904 当全部率、把 70→87 读成安全恶化、把 15–25 年读成单一趋势、把 ESAW 676.8 对 928.53 读成真实风险差、忽略 DPP 清洗等最笨合理基准。两家认为 clear fit（glm、qwen），三家 borderline fit（deepseek、kimi、ling），主要顾虑是研究为捷克单一国家官方统计、不估计真实发生率、自引密度与 DPP 反事实措辞。
- 机检与裁决：P0 与 P1 逐条裁决见下节，v0.3 以 `build_manuscript_v03_cz.py` 从 v0.2 只读生成（34,218 字节，210 行，SHA-256 `a6585f1c73a4a7fd0fe167363360cf2afd8bf17f6f2bff25d34056cdd067a3bf`），摘要 250 词，正文 2,814 词（含标题 2,916 词），20 条文献含 3 条 JPH 自引，2 表 2 图。`reconcile_stage3_v03_numbers_cz.py` 运行 122 项检查 0 失败。

## 四、P0 裁决

- 四家（deepseek、kimi、glm、qwen）明确 P0 none 且 P0_REMAINS no，GLM 独立复算了表 1 全部 33 个率格、分解、DPP 算术、ESAW 因子恒等式、OLS 斜率与 p 值、部门与规模闭合，仅指出 1.23% 与 +25.85% 两处四舍五入基数问题（降级为 P2）与 DPP 措辞（P1），无 P0。
- Ling 的唯一 P0 称 "AI is listed as an author in the references 4–10 (Ratanachina 2026, Namkoong 2023, etc.)"。核查 v0.2：参考文献 4 至 10 作者为 Ratanachina J、Namkoong K、Parreño SJE、Silva L、Ali N、Dharmarajan S、Mahendra IGB，均为人类作者，无任何 AI 列为作者，稿件 Declarations 的 AI use disclosure 写的是编辑与代码辅助，且其本人报告后文亦承认 "The corresponding authors (references 4–10) are human"。裁决：该 P0 为模型幻觉，不成立。v0.3 又将 7 条 JPH 自引减为 3 条（文献 4 至 6，均为人类作者），该提法无任何依据。故 v1 P0 计数为 0。
- 依质量标准第八、九节，v0.3 仍须复评：以 v0.3 与 STROBE v3 为对象做门 B v2 复评，至少 2 家且含至少 1 家未参加 v1 的新厂商，确认 P0 清零。

## 五、P1 逐条裁决与 v0.3 处理

| 编号 | 来源 | 意见 | 裁决 | 理由与 v0.3 处理 |
|---|---|---|---|---|
| A1 | DeepSeek P1.1、Kimi P1-1、GLM P1-1、Qwen P1-1 | DPP 反事实把 2024 年末登记的存量 958,918 人加到 2024 年平均保险人分母，且一律写 "would be"，把上界写成点估计，"decisive" 过强 | 成立 | v0.3 全篇改为 upper-bound illustration：Abstract、Results、Discussion、A3 明写为 2024 年末存量加到 2024 年均分母、假设全部参保、与清洗后 2025 比较属上界，新增半年摊薄变体 5,244.3 千、率 835.5、变化 +11.14%，"decisive" 改 "could materially change"，Limitations 写清假设与 "bounds rather than reconstructs"，Figure 1D 图注与图内标签同步改 |
| A2 | DeepSeek P1.2、GLM P2-1 | 2023 年修订率变 1.23% 用修订后基数，2024–2025 死亡率 +25.85% 由四舍五入率算 | 成立 | v0.3 Results 改 "exact 1.6363 to 1.6153, -1.28%"（78 至 77 为 -1.28%），+25.85% 改 +25.82%（精确计数 70/4,764.8 至 87/4,706.8） |
| A3 | DeepSeek P1.3 | 2023 年死亡修订的性别分列跨源不同未明写 | 成立 | v0.3 Results 写明 SÚIP 2024 与 2025 为 74 男 3 女、ČSÚ 2025 为 73 男 4 女，总数同为 77 |
| A4 | Kimi P1-2、GLM P1-3、DeepSeek Q3.5 | 所谓 denominator factor 混合部门覆盖范围与保险/雇佣差，Implications 称缺口来自分子与分母，方向说反，3,509,387 未给推导 | 成立 | v0.3 更名 denominator-scope factor 并注 "combining sector coverage with the insured-versus-employed difference"，Methods A6 与 Results 写 3,509,387 由 26,113 除以粗率 744.09 推得，Implications 改为分子 scope 造缺口（0.6144）、标准化略扩（0.9096）、denominator-scope 部分抵消（1.3583），并写明去掉该因子比值 0.5589（-44.1%），Figure 2B 标签改 Denominator-scope factor，图注重绘 |
| A5 | GLM P1-2 | 13 件冻结源只数到 12 件，ESAW 死亡标准化率 2.04 与 2.14 无可溯来源 | 部分成立 | 核对 stage2 清单 13 件：2024 年报告含 Word 节选、PDF 节选与 Word 完整版 3 件，v0.3 Methods 明确写 "excerpt in Word and PDF, full Word edition" 与 ČSSZ 2024 及 2026 两份指标。hsw_mi01 确含 severity FAT 的 RT_SINC（阶段 2 脚本直接读取），但旧文献题名只写 non-fatal 造成误解，v0.3 补 "hsw_mi01 supplies non-fatal and fatal standardised incidence rates by NACE activity and severity"，Results、Table S6 注与 Figure 2 图注标 hsw_mi01，文献 20 题名改为 non-fatal and fatal |
| A6 | Kimi P1-3、GLM P2-9、DeepSeek P2.5、Qwen P2.1 | 7/23 条（30.4%）JPH 自引过密，部分主题间接，易被视为引用堆砌 | 成立，减至 3 条 | 保留与主题最直接 3 条：Ratanachina 2026（职业伤害严重度）、Parreño 2024（监测异常检验）、Dharmarajan 2025（报告偏倚清单），删除 Namkoong 2023、Silva 2021、Ali 2025、Mahendra 2025 及对应引文句，文献 23→20，自引 3/20=15%，仍满足 ≥3 条要求 |
| A7 | Kimi P1-4、DeepSeek Q3.4 | 摘要与结论写 "not more accidents" 可能被读成真实风险未变 | 部分成立 | v0.3 摘要 Conclusions 改 "In the published series the 2025 rise reflects a contracting insured denominator, not more counted accidents"，Conclusions 加 "the audit cannot exclude a simultaneous change in true incidence" |
| A8 | Kimi P1-5、Ling P1-2、GLM Q4a、DeepSeek Q4 | 国际可迁移性与公共卫生意义不足，应用 "how the audit protocol transfers" 替代 defensive 表述 | 成立 | v0.3 Implications 增 "The audit protocol (cross-edition reconciliation, denominator decomposition, insurance-rule tracing) transfers to other insurance-based systems"，Limitations 改 "Findings describe the Czech system; the protocol transfers but the numerical reading rules do not"，不夸大为普适规律 |
| A9 | Ling P1-1 | 摘要未明写主发现（分母主导） | 不成立 | v0.2 摘要 Results 已写 "driven by the denominator (log effect +0.01225) not the numerator (-0.00254)"，Ling 漏读。v0.3 保留该句并将摘要压缩至 250 词 |
| A10 | Qwen P1-2 | 结论段未按 What is already known / what does your manuscript add 组织 | 部分成立 | 稿件 Discussion 已有两节原文标题 "What is already known on this topic" 与 "What this study adds"，v0.3 在 What this study adds 写三点贡献并与 Conclusions 呼应，不重复设节 |
| A11 | GLM P2-2、P2-4 | "ČSÚ 2025 adopted it" 属过程推断，16% 的 SÚIP/ESAW 对 ČSÚ 计数差未解释 | 成立 | v0.3 Results 改 "SÚIP had already reported 77 and Eurostat still reports 78"，ESAW 段补 "the sources do not explain this residual gap between inspection-reported and sickness-insurance-counted accidents"，SÚIP 2025 计数 36,076 写入正文 |
| A12 | GLM P2-13、Qwen P2-3 | 摘要 233/250 与正文 3,000/3,000 无修改余量 | 成立 | v0.3 全篇压缩：摘要 250 词（上限 250），正文 2,814 词、含标题 2,916 词（上限 3,000，余量 84），三项文档门禁与词数核对见 `reconcile_stage3_v03_numbers_cz.py` 122 项 0 失败 |

## 六、P2 逐条处理

| 编号 | 来源 | 意见 | 处理 |
|---|---|---|---|
| B1 | Qwen P2-2、Kimi P2-7 | Figure 1C 符号约定易困惑 | 图注加 "positive values denote upward pressure on the rate" |
| B2 | Kimi P2-8 | 一年修订敏感性缺概率语境 | Results 加 "illustrating small-count sensitivity rather than a predicted revision" 并加 Poisson rate ratio 1.24（95% CI 0.91 至 1.70） |
| B3 | Kimi P2-9、GLM Q4f | 捷克语数据库未查 | Limitations 补 "so prior Czech-language audits may have been missed" |
| B4 | GLM P2-5 | 剔除 2020–2021 斜率实现未说明 | Methods A8 与 Results 写 "calendar-year spacing retained"，A8 标 descriptive only |
| B5 | GLM P2-6 | STROBE 6b 文本与引用版本不一致 | STROBE v3 改官方 6b 表述 "For matched studies, give matching criteria and the number of individuals in each group"，表头参考文献改 J Clin Epidemiol 2008;61(4):344-349 与文献 11 一致 |
| B6 | GLM P2-7 | AI 披露须在 Methods 或 Acknowledgements | Methods 增 "Generative AI (DeepSeek Harness) was used for language editing and code drafting; all outputs were verified against the frozen source files"，Declarations 保留 |
| B7 | GLM P2-8 | 文献 2 与 19 一条目两份文件、三个 URL | 文献 2 给出节选与完整版两个 URL，ČSSZ 指标 2024 与 2026 拆为文献 15 与 16 |
| B8 | GLM P2-10 | 第二大部门批发零售漏列 | Implications 补 wholesale and retail trade |
| B9 | DeepSeek P2.3 | 部门率分母未说明 | Results 改 "Rates per 100,000 insured persons in each section" |
| B10 | Kimi P2-11 | 关键词 Insurance 过宽 | 改 Insurance data |
| B11 | DeepSeek P2.6 | "we found no peer-reviewed study" 须保留限定 | 改 "Within a search limited to OpenAlex, Crossref and PubMed ... we identified no peer-reviewed study" |
| B12 | Kimi P2-6、Qwen Q3 | 2025 单年部门与规模分布被写成趋势或预防优先 | Implications 加 "In the 2025 cross-section only" 与 "these are descriptive distributions, not trends"，删去与 2025 单年数据无直接对应的干预推断句 |
| B13 | DeepSeek P2.4 | SÚIP 2025 计数未给 | 正文加 36,076 |
| B14 | DeepSeek P2.2 | 11 个点 OLS p 值可能误导 | Methods A8 标 descriptive only |
| B15 | GLM P2-11 | 死亡 70→87 缺区间或检验 | Results 加 Poisson rate ratio 1.24（95% CI 0.91 至 1.70） |
| B16 | GLM P2-4 | 16% 计数差无解释 | 在 Results 明写来源未解释该残差，不强行归因 |

## 七、不成立的提法（逐条记录）

- Ling P0 "AI 列为参考文献 4–10 作者"：参考文献 4–10 均为人类作者，AI 未列为作者，模型自相矛盾，裁决不成立。
- Ling P1-1 "摘要未写主发现"：v0.2 摘要已有 "driven by the denominator (log effect +0.01225) not the numerator (-0.00254)"，不成立。
- Ling P2 "Table 1 注缺 rates recomputed from counts"：v0.2 Table 1 注原文已写 "Rates are recomputed from counts"，不成立。
- Qwen P1-2 "结论须另设 known/adds 小节"：JPH 指南要求的是按两问组织结论段，稿件 Discussion 已用两节原标题承载，v0.3 在 What this study adds 三点化并与 Conclusions 呼应，不再重复设节。
- GLM P1-2 "ESAW 死亡标准化率无来源"：数据集 hsw_mi01 确实含 severity FAT 的 RT_SINC，问题在文献题名只写 non-fatal，已按部分成立处理并修正题名与 Methods 说明。

## 八、v0.3 产出与门禁

- 主稿 `Manuscript_draft_v0.3.md`（34,218 字节，210 行，SHA-256 `a6585f1c73a4a7fd0fe167363360cf2afd8bf17f6f2bff25d34056cdd067a3bf`），摘要 250 词，正文 2,814 词（含标题 2,916 词），20 条文献首现顺序 1 至 20，JPH 自引 3 条（文献 4 至 6），2 表 2 图。
- `STROBE_checklist_en_v3_Czech.md`（11,364 字节，SHA-256 `ee1acecfe97e49d843c7aacdc29d2ebbb8909b9624c579baf0c601d20dbc9426`，44 行，34 子项 33 Reported 与 1 N/A）。
- `Supplementary_Tables_S1_S6_Czech_v03.md`（12,349 字节，SHA-256 `31891d7b67f23723843c96d9326a00f9852f1b3ebb1ecef6d3dbfdece4224102`）。
- 图件重绘：`make_figures_cz.py` 改 Panel 1D 标签（upper-bound illustration、if all DPP added、all 958,918 end-2024 DPP registrations added）与 Panel 2B 标签（Denominator-scope factor），两幅 PNG/TIFF 重出，`build_figure_manifest_cz.py` 重建 `figure_sources.json`，`verify_figures_cz.py` 137 项 0 失败，Figure 1 与 Figure 2 已用 read_image 逐张目检无重叠无裁切无乱码。新哈希：Figure 1 PNG 828,592 字节 `d140d47266be...`、TIFF 1,602,054 字节 `9f965769e208...`，Figure 2 PNG 701,717 字节 `a2137a5eb293...`、TIFF 1,263,708 字节 `923744420c34...`，`figure_captions.md` 2,401 字节 `56f709ffb11f...`。
- `reconcile_stage3_v03_numbers_cz.py` 运行 122 项检查 0 失败，输出 `stage3_v03_numbers_reconciliation.json` 与 `Numbers_traceability_stage3_v03_Czech.md`。
- 三项文档门禁与 `paper_quality_gate.py` 结果见 `阶段3_v0.3_门B_v1修订记录_20261229.md` 与 `stage3_v03_doc_gates_cz.json`。

## 九、下一步

- 以 v0.3 与 STROBE v3 为对象做门 B v2 复评，至少 2 家且含至少 1 家未参加 v1 的新厂商（拟 DeepSeek、GLM 与 ByteDance Seed，或 Kimi），确认 P0 清零并核查 P1 修订无新问题，随后门 A 逐页目检、门 C、公开仓库匿名回读一致、Title Page 与 Cover Letter 与投稿包与提交前检查记录，按 JPH ScholarOne 提交。
