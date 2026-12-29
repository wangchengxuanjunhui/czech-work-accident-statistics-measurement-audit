# 对抗自审记录（Gate B v2 复评）· 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计

> 日期：2026-12-29 ｜ 候选：round-027 候选 3（P2，捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计）｜ 目标刊：Journal of Public Health（JPH，Original Paper）｜ 起点稿：`Manuscript_draft_v0.3.md`（34,218 字节，210 行，SHA-256 `a6585f1c73a4a7fd0fe167363360cf2afd8bf17f6f2bff25d34056cdd067a3bf`）与 `STROBE_checklist_en_v3_Czech.md`（11,364 字节，SHA-256 `ee1acecfe97e49d843c7aacdc29d2ebbb8909b9624c579baf0c601d20dbc9426`）｜ 结束状态：四家（含未参加 v1 的新厂商 ByteDance Seed）独立复评，全部 P0 none 且 P0_REMAINS no，P0 清零成立。P1 合并 11 项，10 项成立或部分成立并在 v0.4 改毕，1 项不成立并写明理由。v0.4 131 项对账 0 失败，后续门禁见 v0.4 记录。

## 一、门 B v2 设计

- 以 v0.3 与 STROBE v3 为对象，未改 v0.3。新建 `_src/round027_czech/stage3/build_gateB_prompt_cz_v2.py`，生成四份独立 prompt，含 JPH 信息与 Aims & Scope 原文、v0.3 修订说明（逐条列出 v1 的 P1 与 P2 裁决和 v0.3 处理）、v0.3 门禁证据与复评角色。四份 prompt 分别 61,743、61,962、61,104、61,311 字符，身份串断言 0 命中。元数据 `gateB_cz_v2_prompts_meta.json`。
- 四家独立作答，均 `ok=true` 且 `finish_reason=stop`。原始回复、文本与 prompt 存阶段 3 目录，汇总元数据 `gateB_cz_v2_meta.json`。

| 键 | 厂商与角色 | 模型 | 耗时秒 | 文本字符 | 文本 SHA-256 前 16 位 | prompt SHA-256 前 16 位 |
|---|---|---|---:|---:|---|---|
| deepseek | DeepSeek，对抗复评 | deepseek-v4-pro | 366.2 | 7,213 | bde2b36072c79c6a | e50f51eaf9a522dc |
| glm | 智谱，复核 | zai-org/GLM-5.3（SiliconFlow） | 1,117.1 | 19,105 | 0e37e8f3818113a6 | de94f638f3376b35 |
| kimi | Moonshot，独立对抗 | Pro/moonshotai/Kimi-K2.6（SiliconFlow） | 666.0 | 10,350 | 7671f8191894228b | 20925b2be2a35e0a |
| seed | ByteDance，新厂商独立复核 | ByteDance-Seed/Seed-OSS-36B-Instruct（SiliconFlow） | 85.6 | 8,110 | b19ebd97a307cf0c | 6c1f842e25ca1259 |

## 二、四家复评结论汇总

| 厂商 | 总体建议 | P0 | P0_REMAINS | P1 条数 | P2 条数 | 适配判断 |
|---|---|---|---:|---:|---:|---|
| deepseek | Minor revision | none | no | 0 | 5 | clear fit |
| glm | Minor revision | none | no | 5 | 8 | borderline leaning clear fit |
| kimi | Minor revision | none | no | 4 | 4 | borderline |
| seed | Minor revision | none | no | 3 | 4 | clear fit |

- 四问要点：四家一致确认 v0.3 的核心贡献与数字成立。GLM 独立复算了表 1 全部 33 个率格、分解、DPP 两套算术、ESAW 因子恒等式、闭合、斜率与 20 条文献顺序，确认 v1 的 P1 修订均已落实。DeepSeek 确认 v0.3 已无 P1，仅余 P2 精度与措辞。Seed 确认 v0.3 处理了 v1 全部 P1 与 P2，适配 clear fit。Kimi 认为仍属 borderline，主要顾虑是单国技术审计与可迁移性表述，并在 v0.4 中把表述由 "transfers" 改为 "may transfer ... not applied beyond the Czech data here"。
- P0：四家全部 none 且 P0_REMAINS no，含未参加 v1 的新厂商 ByteDance Seed。v1 Ling 的唯一 P0 已裁决为幻觉。按质量标准第八、九节，P0 清零由 v2 复评确认。

## 三、P1 逐条裁决与 v0.4 处理

| 编号 | 来源 | 意见 | 裁决 | 理由与 v0.4 处理 |
|---|---|---|---|---|
| B1 | GLM P1-4、Kimi P1-1、DeepSeek P2-1、Seed P1-3 | 1.24 是死亡计数比 87/70 而非率比，被标为 Poisson rate ratio 且挂在一年修订句后 | 成立 | v0.4 Results 改为 "The 2024-2025 fatal rate ratio was 1.26 (95% CI 0.92 to 1.72), which includes no change"，由精确计数与投保人数偏移算得（1.2582，CI 0.9185 至 1.7235），移到观测比较，一年修订敏感性另起分句 |
| B2 | GLM P1-2 | 917.2 对 2024 率的 "(0.26% below 2024)" 由四舍五入中间值算，精确为 -0.25% | 成立 | v0.4 改 "(0.25% below 2024)"，以未舍入率 917.226 对 919.557 复算 |
| B3 | GLM P1-1、DeepSeek P2-3 | 904 对 928.53 的 "24.71 (2.73%) below" 方向与基数错，2.73% 是 928.53 高于 903.82 的比例，低于 928.53 应为 2.66% | 成立 | v0.4 Results 与 Table 1 注改 "24.71 per 100,000 (2.66%) below the all-accident rate of 928.53, which is 2.73% higher"，并注明假设 904 使用总保险人分母 |
| B4 | GLM P1-3、DeepSeek P2-2 | ESAW 死亡比较 25.93%、45.58% 与 17.53% 由已舍入率 1.62、1.47、2.91 算，精确计数给 26.29%、45.67%、17.66% | 成立 | v0.4 Results 写 "25.93% and 45.58% higher on the published rounded rates"，Figure 2 图注、Table S4 与 Table S6 注同步写明死亡差用已发布舍入率，保留与冻结面板及图件一致的 25.93 与 45.58 与 17.53，并在本记录留档精确值 26.29、45.67、17.66 |
| B5 | GLM P1-5 | Main findings 写 "one cell changed" 与摘要与 Results 的 "two changed" 矛盾 | 成立 | v0.4 改 "yet two cells changed, both for 2023 fatal accidents (total 78 to 77, male 74 to 73; SÚIP had already reported 77 and Eurostat still reports 78)" |
| B6 | Kimi P1-2 | 完整枚举的官方汇总序列报告 p 值不当，且 Methods 已标 descriptive only | 成立 | v0.4 删除 Results 与 Table 2 注全部 p 值，仅保留描述性斜率（-12.18、-23.31、-2.55、-12.19），Methods A8 已写 descriptive only，正文 p 值 0 处 |
| B7 | Kimi P1-3 | 文献 6（Dharmarajan 2025 先天畸形报告清单）用于一般监测报告偏倚清单过泛 | 部分成立 | v0.4 将 Introduction 与 What is already known 的表述窄化为 "compiled a reporting-bias checklist for congenital anomaly prevalence studies [6]"，Implications 改 "following the logic of reporting checklists [6]"，保留为第 3 条 JPH 自引以满足 ≥3 条要求，不再扩大其原意 |
| B8 | Kimi P1-4 | "The audit protocol transfers to other insurance-based systems" 无证据，属断言 | 成立 | v0.4 改 "may transfer to other insurance-based systems; it was not applied beyond the Czech data here"，Limitations 改 "the protocol may transfer but the numerical reading rules do not" |
| B9 | Seed P1-1 | DPP 上界的假设（全部参保、线性累积）未在 Figure 1D 等位置明写 | 部分成立 | A3、Results 与 Limitations 在 v0.3 已写假设，v0.4 Figure 1D 图注补 "assumed sickness-insured" 与 "half-year prorated from July 2024 assuming linear accrual"，并统一称 upper-bound denominator illustration 与 lower-bound counterfactual rate |
| B10 | Seed P1-2 | ESAW 分子范围应说明排除自雇等 | 不成立，不采纳 | 冻结的 Eurostat 元数据不支持 "ESAW 排除自雇" 这一断言，不得写入未经核实的范围说明。稿件已写明分子因子为 ESAW A+C-N 计数对全国超 3 天计数，denominator-scope 因子合并部门覆盖与保险/雇佣差，Table S6 与图注均有 |
| B11 | Seed P1-3 | 死亡率不确定性表述偏轻 | 部分成立 | v0.4 已写率比 1.26（95% CI 0.92 至 1.72）"which includes no change"，保留 small-count sensitivity 句与 Limitations 小样本说明 |

## 四、P2 逐条处理

| 编号 | 来源 | 意见 | 处理 |
|---|---|---|---|
| C1 | DeepSeek P2-4 | Table 2 注 DPP 反事实未限定 | v0.4 Table 2 注改 "As an upper-bound denominator illustration (all 958,918 end-2024 DPP registrations assumed sickness-insured ...)" 并写摊薄变体 835.5 与 +11.14% |
| C2 | DeepSeek P2-5 | Discussion 标题与 JPH 原文 What does your manuscript add 不完全一致 | v0.4 标题改 "### What does your manuscript add"，STROBE 行名同步 |
| C3 | GLM P2-1 | STROBE v3 1b 注仍写 233 词 | STROBE v4 改 247 词 |
| C4 | GLM P2-2 | P1-D 声称的 0.5589 句在 v0.3 正文缺失 | v0.4 Implications 补 "without which the ratio would be 0.5589 (44.1% lower)" |
| C5 | GLM P2-3 | A6 推导缺 x 100,000 | v0.4 Methods A6 改 "(implied ESAW employed persons = 26,113 / 744.09 x 100,000 = 3,509,387)" |
| C6 | GLM P2-4 | 文献 16 域名 cssz.gov.cz 与文献 12 路径含 + | 两处 URL 与阶段 2 冻结源清单（stage2_cz_source_manifest.json）及已冻结文件逐字节一致，属官方原始链接，不改 |
| C7 | GLM P2-5 | 2024 与 2025 均已清洗，published +0.98% 本身口径一致 | v0.4 Main findings 补 "both published years are cleaned, so the published comparison is convention-consistent; the 2024 DPP cleaning nevertheless bounds comparisons with earlier years" |
| C8 | GLM P2-6 | "small residual break" 的 small 未证 | v0.4 Limitations 删 "small" |
| C9 | GLM P2-7 | ESAW 死亡差未分解 | v0.4 Results 补 "the fatal gap was not decomposed because the frozen datasets contain no corresponding fatal employed-person denominator" |
| C10 | GLM P2-8 | "Segmented windows fit better" 无拟合统计 | v0.4 改 "Slopes differ markedly across windows" |
| C11 | Kimi P2-1 | 上界用词方向 | v0.4 统一为 upper-bound denominator illustration 与 lower-bound counterfactual rate，Results、Limitations、图注一致 |
| C12 | Kimi P2-2 | 904 复算假设总保险人分母未说明 | v0.4 Results 补 "this assumes the mean uses total insured persons" |
| C13 | Kimi P2-3 | 摘要缺真实发生率 caveat | v0.4 摘要 Conclusions 补 "the audit cannot exclude a change in incidence"，并压缩摘要至 247 词 |
| C14 | Kimi P2-4、Seed P2-4 | 率比句与一年修订句混在同一分号句，图注半年度摊薄起点未写 | v0.4 拆为两句，Figure 1D 图注写 "from July 2024 assuming linear accrual" |
| C15 | Seed P2-1 | 称摘要 233 词 | v0.3 摘要实为 250 词（v0.4 为 247 词），不成立，STROBE 注已更新 |
| C16 | Seed P2-2 | STROBE 6b 注释可更清楚 | STROBE v4 保留官方 6b 匹配表述与 cell-level analogue 注，含 120 个重叠单元与无排除说明 |

## 五、不成立的提法

- Seed P2-1 "摘要 233 词"：v0.3 摘要 250 词、v0.4 247 词，v1 的 233 词是 v0.2 数字，不成立。
- Seed P1-2 "ESAW 排除自雇"：冻结源元数据无此记载，不采纳，见 B10。
- GLM P2-7 "ESAW 死亡差应分解"：v0.4 已写明未分解原因，属可接受说明而非缺陷。

## 六、v0.4 产出与核验

- 主稿 `Manuscript_draft_v0.4.md`（35,078 字节，210 行，SHA-256 `be1d2c8a17f7826b6308a2960da234949de6462b8deb172851054b0cdef4a59b`）：摘要 247 词，正文 2,885 词（含标题 2,988 词），20 条文献首现顺序 1 至 20，JPH 自引 3 条（文献 4 至 6），2 表 2 图，正文 p 值 0 处。
- `STROBE_checklist_en_v4_Czech.md`（11,373 字节，SHA-256 `a7a45cfd11171f00b83edd462e8f27f24daf43bb6cf4316906b25f85d5de66e5`，34 子项 33 Reported 与 1 N/A），`Supplementary_Tables_S1_S6_Czech_v04.md`（12,487 字节，SHA-256 `7a6b1a6418a961993daf0dc6bfe6e268d0422308fdd6596c97729c3536d1c47f`）。
- 图注 `figures/figure_captions.md` 2,613 字节 `c2a3aece29a9...`，`build_figure_manifest_cz.py` 重建 `figure_sources.json`，`verify_figures_cz.py` 137 项 0 失败，两幅图像像素与 v0.3 相同（PNG d140d47266be... 与 a2137a5eb293...，TIFF 9f965769e208... 与 923744420c34...）。
- `reconcile_stage3_v04_numbers_cz.py` 131 项检查 0 失败，输出 `stage3_v04_numbers_reconciliation.json` 与 `Numbers_traceability_stage3_v04_Czech.md`。
- 文档门禁与 `paper_quality_gate.py` 结果见 `阶段3_v0.4_门B_v2复评与v0.4修订记录_20261229.md` 与 `stage3_v04_doc_gates_cz.json`。

## 七、下一步

- 以 v0.4 为对象做门 A 逐页目检、门 C 机械检查、公开仓库匿名回读一致、Title Page 与 Cover Letter 与投稿包与提交前检查记录，按 JPH ScholarOne 提交并上锁记台账。
