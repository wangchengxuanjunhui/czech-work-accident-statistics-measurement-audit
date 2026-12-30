# 数字对账 · Manuscript_en_v1.2_JOS.md（R-06 第③步 Journal of Official Statistics 版 v1.2，2026-12-30）

- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（58,214 字节，330 行，SHA-256 `7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d`），v1.1 基线 `Manuscript_en_v1.1_JOS.md`（57,837 字节，SHA-256 `1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51`）与 v1 基线 `Manuscript_en_v1_JOS.md`（56,579 字节，SHA-256 `b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6`）未改。
- 对账脚本：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS.py`。结果 JSON：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS_result.json`。
- 真源：`阶段2-B-捷克工作事故统计测量审计/stage2_cz_results.json`（21,303 字节，SHA-256 `f7eecfbd4ef80c20a063a9c33ace128747021168edcf858aff508fadd06f4654`）、五件冻结面板 CSV、`_src/round027_czech/stage3/retreat_r06/external_benchmark_r06.json`（9,708 字节，SHA-256 `ba01e6ca353db7c0d35978f2952c41a24226f4a2037c441aea3e4a5b13c42652`）与两套 Eurostat 原始提取（hsw_mi01 五邻国 `6e2f95171107`…，lfsa_egan2 捷克 `0ae88dc41e7f`…）。
- 基线未改：`Manuscript_draft_v0.6.md`（34,789 字节，SHA-256 `9fc52290903e`…）、`Supplementary_Tables_S1_S7_JOS_v1.md`（16,082 字节，SHA-256 `cf096577e808`…）。
- 检查项：127 项，PASS 127，FAIL 0，结论 **PASS**。

## 一、检查范围与口径

1. 输入冻结：v1.2 稿 58,214 字节、330 行、SHA-256 7665d52d…，v1.1 基线 57,837 字节、SHA-256 1749dcaa… 与 v1 基线 56,579 字节、SHA-256 b440a002… 未改，v0.6 稿 34,789 字节、SHA-256 9fc52290… 未变，阶段 2 结果 JSON、两套 Eurostat 原始提取与外部基准 JSON 的字节数与 SHA-256 全部与冻结值一致。
2. 结构与期刊硬项：单段非结构摘要 139 词不超过 150 且无引文，关键词 6 个，正文 5,983 词落在 5,000 至 6,500 目标区间，7 节，P1 至 P8 八项程序齐备，24 条 Chicago 作者年份文献含 5 条 JOS 本刊自引，3 表 2 图，双匿名主稿无作者身份 token。
3. 面板与主结果：Table 1 的 11 行 9 列共 99 格逐格对冻结面板 CSV，三个率按计数与参保人数逐行复算，2015 至 2025 与 2024 至 2025 的端点变化、对数分解三项、两个反事实率与率比 Poisson 区间全部独立重算。
4. 分母断点与跨版次修订：DPP 登记人数 4,670,825 至 5,629,743、958,918、上界分母 5,723.7、率 765.5、变化 21.30%、半年分摊 5,244.3 与 835.5 与 11.14%。120 格中 2 格修订、2023 年死亡 78 至 77、男性 74 至 73、率 1.64 至 1.62、精确值 1.6363 至 1.6153 与 -1.28%，修订比例 2/120 由 Beta 分布复算 Clopper-Pearson 区间 0.20% 至 5.89%。
5. 率口径与 2025 截面：报告均值 904 复算为 903.82、与 928.53 的差 24.71 及相对差 2.66% 与 2.73%，短缺勤 710 至 1,059 至 1,163、行业与规模六类份额与排序、性别率变化均对阶段 2 结果与冻结面板逐项比对。
6. 国家-ESAW 三因子恒等式：2023 与 2024 的分子因子、分母范围因子、标准化因子与国家 implied 受雇人数从计数与率重算，乘积复算为 0.7591 与 0.7464，跨源 35,762 对 35,763、35,874、16.10% 与 15.20%，NACE 未分配 4,048 与 5,128 与 26.68%。
7. 外部官方基准：从两份 Eurostat 原始提取按维度索引重新解析 7 国 3 年非致死与致死标准化率，重算中欧比值与差、跨口径低估 14.32 与 15.54 个百分点、LFS A+C+N 就业 3,703.8 与 3,751.2 千与 implied 分母 3,509,387 与 3,455,657 的缺口、LFS 分母因子 1.2870 与 1.2702、部分积 0.7193 与 0.6876 与残差 1.0554 与 1.0855。
8. 敏感性与不确定性：六个趋势窗口斜率与 p 值用 scipy 线性回归从面板重算，口径、性别、分母、短缺勤、一例修订敏感性逐项核对，Poisson 率区间用卡方分布重算并与外部基准 JSON 的 uncertainty 段比对。
9. 数字溯源：正文与表格全部关键数字 token 逐条断言在位，摘要全部数字均在正文出现，旧 JPH 标记与旧数值清零，Table 2 与 Table 3 单元格逐格核对。
10. v1.2 小修专项：逐行比对确认 v1.2 相对 v1.1 仅改 20 行（5、7、65、85、109、113、121、131、133、145、151、169、171、173、175、177、179、199、253、273），单一作者声明、九个无加粗标签与全部采信 P2 措辞逐一断言，2015 年国家口径死亡率对 EU-27 2.91 对 2.65 的 +9.81% 与 Table 3 第 7 行 9.81 复算一致。

## 二、分组检查结果

### I. 输入冻结与哈希校验（12 项，PASS 12）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| I1 | Manuscript_en_v1.2_JOS.md frozen: 58,214 bytes, 330 lines, SHA-256 7665d52d... | PASS | (58214, 330, '7665d52d069b') |
| I1b | Manuscript_en_v1.1_JOS.md baseline unchanged: 57,837 bytes, 330 lines, SHA-256 1749dcaa... | PASS | (57837, '1749dcaabd84') |
| I1c | Manuscript_en_v1_JOS.md baseline unchanged: 56,579 bytes, 330 lines, SHA-256 b440a002... | PASS | (56579, 'b440a0026a66') |
| I2 | Manuscript_draft_v0.6.md unchanged: 34,789 bytes, SHA-256 9fc52290... | PASS | 9fc52290903e |
| I3 | stage2_cz_results.json unchanged: 21,303 bytes, SHA-256 f7eecfbd... | PASS | f7eecfbd4ef8 |
| I4 | external_benchmark_r06.json unchanged: 9,708 bytes, SHA-256 ba01e6ca..., 26 checks 0 failed | PASS | ba01e6ca353d |
| I5 | benchmark_esaw_mi01_eu27_neighbours.json frozen: 5,851 bytes, SHA-256 6e2f9517... | PASS | 6e2f95171107 |
| I6 | benchmark_lfs_employment_CZ_2023_2024.json frozen: 5,177 bytes, SHA-256 0ae88dc4... | PASS | 0ae88dc41e7f |
| I7 | Supplementary_Tables_S1_S7_JOS_v1.md present: 16,082 bytes | PASS | 16082 |
| I8 | five frozen stage-2 CSVs present | PASS |  |
| I9 | v1.2 manuscript cites 13 frozen official files and two frozen Eurostat extracts | PASS |  |
| I10 | v0.6 and v1.2 differ (v1.2 is a new JOS version, not a copy) | PASS |  |

### S. 结构与期刊硬项（10 项，PASS 10）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| S1 | abstract single paragraph, 139 words (<=150), no citations | PASS | 139 |
| S2 | keywords = 6 | PASS | ['official statistics', 'statistical quality', 'measurement error', 'register-based statistics', 'data revision', 'work accidents'] |
| S3 | main text body 5,983 words within 5,000-6,500 | PASS | 5983 |
| S4 | section word counts Introduction 790, Data 435, Methods 1,165, Results 2,259, Discussion 1,140, Conclusions 194 | PASS | {'Abstract': 153, '1': 790, '2': 435, '3': 1165, '4': 2259, '5': 1140, '6': 194, '7': 150, 'Tables': 1349, 'References': 906} |
| S5 | seven numbered sections, P1-P8 framework named | PASS |  |
| S6 | 24 references and 5 JOS self-citations | PASS | (24, 5) |
| S7 | 3 tables and 2 unbolded figure legends | PASS |  |
| S8 | Chicago author-year style, no numeric bracket citations or footnotes | PASS |  |
| S9 | double-anonymous main text: no author identity tokens | PASS |  |
| S10 | Figure 1 and Figure 2 legends match the figures folder files | PASS |  |

### P. 面板与 Table 1（7 项，PASS 7）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| P1 | main panel 11 rows 2015-2025 in order | PASS |  |
| P2 | panel closure: men + women = all for accidents, gt3 and fatal, 11 years | PASS |  |
| P3 | short = all - gt3 for all 11 years | PASS |  |
| P4 | all three published rates recompute from counts and insured persons for 11 years | PASS |  |
| P5 | Table 1 has 11 data rows and 9 columns | PASS | 11 |
| P6 | Table 1 all 99 cells match the frozen panel CSV | PASS |  |
| P7 | Table 1 2023 fatal is revised value 77 and fatal rates 2.91 / 1.62 / 1.47 / 1.85 | PASS |  |

### E. 端点变化（10 项，PASS 10）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| E1 | 2015-2025 accidents 46,331 to 43,704 (-5.67%) | PASS | -5.67 |
| E2 | 2015-2025 insured 4,507.0 to 4,706.8 (+4.43%) | PASS |  |
| E3 | 2015-2025 all rate 1,027.98 to 928.53 (-9.67%) | PASS |  |
| E4 | 2015-2025 more-than-3-day 45,621 to 42,541 (-6.75%), fatal 131 to 87 (-33.59%), severe 1,311 to 783 (-40.27%) | PASS |  |
| E5 | fatal rate 2.91 to 1.85 per 100,000 | PASS |  |
| E6 | 2024-2025 accidents 43,815 to 43,704 (-111, -0.25%) | PASS |  |
| E7 | 2024-2025 insured 4,764.8 to 4,706.8 (-58.0, -1.22%) | PASS |  |
| E8 | 2024-2025 all rate 919.56 to 928.53 (+8.97, +0.98%) | PASS |  |
| E9 | 2024-2025 fatal 70 to 87 (+24.29%), severe 746 to 783 (+4.96%) | PASS |  |
| E10 | 2024-2025 fatal rate 1.47 to 1.85 (+25.82% from exact counts) | PASS | 25.817 |

### D. 2024-2025 对数分解（5 项，PASS 5）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| D1 | accident ratio 0.9975, insured ratio 0.9878, rate ratio 1.0098 | PASS | (0.99747, 0.98783, 1.00976) |
| D2 | log numerator -0.00254, denominator +0.01225, net +0.00971 | PASS | (-0.002537, 0.012247, 0.009711) |
| D3 | counterfactual 917.2 (0.25% below 2024) and 930.9 | PASS | (917.23, 930.89, -0.254) |
| D4 | rate ratio 1.0098 95% interval 0.9965 to 1.0232 | PASS | (0.99647, 1.02323) |
| D5 | stage2 decomp JSON equals recomputation | PASS |  |

### K. DPP 分母断点（6 项，PASS 6）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| K1 | registered employees 4,670,825 to 5,629,743 (+958,918, +20.5%) | PASS | 20.53 |
| K2 | average insured employees 4,667.9 (2023) and 4,669.4 (2024) | PASS |  |
| K3 | uncleaned denominator 5,723.7 thousand (+20.13%) | PASS |  |
| K4 | upper-bound 2024 rate 765.5 and 2024-2025 change +21.30% | PASS | (765.5, 21.297) |
| K5 | prorated denominator 5,244.3 (+10.06%), rate 835.5, change +11.14% | PASS | (5244.26, 835.49, 11.137) |
| K6 | Sep 2025: 5,025,381 registered, 4,438,074 insured, 587,307 DPP without insurance (11.69%) | PASS | 11.687 |

### R. 跨版次修订（6 项，PASS 6）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| R1 | 10 overlap years, 120 cells, 2 revised cells (both 2023 fatal) | PASS |  |
| R2 | 2023 fatal 78 to 77, male 74 to 73, female 4 unchanged | PASS |  |
| R3 | SÚIP reports both 77 (74+3), ČSÚ 2024 and Eurostat 2023 release still 78 | PASS |  |
| R4 | 2023 fatal rate 1.64 to 1.62 (exact 1.6363 to 1.6153, -1.28%) | PASS | (1.6363, 1.6153, -1.282) |
| R5 | revision proportion 2/120 = 1.67%, Clopper-Pearson 0.20% to 5.89% | PASS | (1.667, np.float64(0.202), np.float64(5.891)) |
| R6 | one-case revision of 2024 fatal (69) -> 2025 increase 26.09%, 70 agreed in five sources | PASS |  |

### T. 两个率口径与 2025 截面（11 项，PASS 11）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| T1 | stage2 report_904_check = 903.82 | PASS |  |
| T1b | 903.82 recomputes from precise insured 4,706,794 | PASS | 903.821 |
| T1c | 24.71 gap and 2.66% / 2.73% relative gaps | PASS | (2.661, 2.734) |
| T2 | short absences 710 (1.53%) -> 1,059 (2.42%) -> 1,163 (2.66%), +63.80% and +9.82% | PASS |  |
| T3 | more-than-3-day accidents fell 0.50% in 2024-2025 | PASS |  |
| T4 | 20 NACE sections sum to 42,541, women 15,086, six size classes sum to 42,541 | PASS |  |
| T5 | manufacturing 14,558 (34.22%), trade 5,161 (12.13%), transport 4,178 (9.82%), health 3,380 (7.95%), construction 3,065 (7.20%), top3 56.2% | PASS |  |
| T6 | sector rates 2,378 / 2,171 / 1,745 / 1,450 / 1,304 high and 71 / 95 / 161 low, 33.5-fold | PASS |  |
| T7 | size shares 12,761 (30.00%), 11,167 (26.25%), 7,733 (18.18%), 6,094 (14.33%), 4,526 (10.64%), 260 (0.61%) | PASS |  |
| T8 | women 41.91% in largest class, 11.15% self-employed, sex rates men 1,225.84 to 1,222.17 (-0.30%), women 623.73 to 645.54 (+3.50%) | PASS |  |
| T9 | women's accidents +2.35%, men's -1.62% | PASS |  |

### W. 国家-ESAW 三因子恒等式（10 项，PASS 10）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| W1 | 2023 ESAW 676.8, national gt3 891.56, all 912.04, 24.09% below, ratio 0.7591 | PASS |  |
| W2 | 2023 factors: numerator 0.6144, denominator-scope 1.3583, standardisation 0.9096, product 0.7591 | PASS |  |
| W3 | implied ESAW employed 2023 = 26,113 / 744.09 x 100,000 = 3,509,387 | PASS | 3509387.3 |
| W4 | numerator splits 0.8415 (35,762/42,500) and 0.7302 (26,113/35,762) | PASS |  |
| W5 | 2024 ratio 0.7464 (-25.36%), 669.81 vs 897.33, factors 0.5856, 1.3788, 0.9244 | PASS |  |
| W6 | ESAW total vs SÚIP 2023: 35,762 vs 35,763, 2024 equal 35,874 | PASS |  |
| W7 | SÚIP vs national: 16.10% below in 2024 (35,874 vs 42,756), 15.20% in 2025 (36,076 vs 42,541) | PASS |  |
| W8 | ESAW NACE sections: 31,714 / 35,762 and 30,746 / 35,874, unallocated 4,048 and 5,128 (+26.68%), non-A+C-N 9,649 and 10,835 | PASS |  |
| W9 | 2015-2024: ESAW 968.02 to 669.81 (-30.81%), national gt3 1,012.23 to 897.33 (-11.35%), gap -4.37% to -25.36% | PASS |  |
| W10 | fatal ESAW 2.04 (2023) and 2.14 (2024) vs national 1.62 and 1.47: +25.93% and +45.58% on rounded rates | PASS |  |

### B. 外部官方基准与 Table 3（11 项，PASS 11）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| B1 | raw Eurostat values match Table 3 Panel A (EU-27, CZ, AT, DE, HU, PL, SK, 2015/2023/2024 non-fatal and fatal) | PASS |  |
| B2 | CZ vs EU-27 non-fatal: 0.5315 and -46.85% (2015), 0.4512 and -54.88% (2023), 0.4575 and -54.25% (2024) | PASS |  |
| B3 | EU-27 fell 19.61% and Czech ESAW fell 30.81% over 2015-2024 | PASS |  |
| B4 | 2024 comparator ordering: CZ 669.81 > HU 660.20 > SK 449.79 > PL 440.58, < DE 1,582.32 and AT 1,456.66 | PASS |  |
| B5 | cross-measure: -40.56% (2023) and -38.71% (2024), understatement 14.32 and 15.54 pp | PASS | (-40.561, -38.711, 14.318, 15.54) |
| B6 | fatal: 3.42 vs 2.65 (+29.06%, 2015), 2.04 vs 2.09 (-2.39%, 2023), 2.14 vs 2.10 (+1.90%, 2024) | PASS |  |
| B7 | fatal 2015-2024 change -37.43% (CZ) and -20.75% (EU-27), national vs EU-27 ESAW -22.49% (2023) and -30.00% (2024) | PASS |  |
| B8 | LFS A+C-N 3,703.8 (2023) and 3,751.2 (2024), total 5,042.0 and 5,171.0 | PASS |  |
| B9 | implied ESAW denominator 3,509,387 / 3,455,657, 5.25% / 7.88% below LFS | PASS |  |
| B10 | LFS-based denominator factors 1.2870 / 1.2702, partial products 0.7193 / 0.6876, gaps -28.07% / -31.24% | PASS | (1.287, 1.2702) |
| B11 | residual factors 1.0554 / 1.0855 (5.54% / 8.55%) | PASS |  |

### V. 敏感性与 Poisson 区间（11 项，PASS 11）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| V1 | full-period slope -12.18 (p=0.0034, R2=0.634, n=11) | PASS |  |
| V2 | 2015-2019 slope -23.31 (p=0.0252, n=5), 2022-2025 -2.55 (p=0.7224, n=4) | PASS |  |
| V3 | excluding windows: -12.19 (excl 2020-2021), -12.31 (excl 2022), -12.16 (excl 2020-2022) | PASS |  |
| V4 | definition: -10.71% vs -9.67% (2015-2025), +0.72% vs +0.98% (2024-2025), share 98.47% to 97.34% | PASS |  |
| V5 | employees-only 938.34 to 947.61 (+0.99%), self-employed 2.01% of insured and 0.61% of gt3 | PASS |  |
| V6 | short absences 710 to 1,163 (+9.82% in 2024-2025), one-case revision +24.29% to +26.09% | PASS |  |
| V7 | Poisson intervals recompute: fatal 1.15-1.86 (2024), 1.48-2.28 (2025), 1.27-2.02 (2023 revised) | PASS | (np.float64(1.15), np.float64(1.86), np.float64(1.48), np.float64(2.28), np.float64(1.27), np.float64(2.02)) |
| V8 | all-accident rate intervals 911.0-928.2 (2024) and 919.8-937.3 (2025) | PASS | (np.float64(910.97), np.float64(928.21), np.float64(919.84), np.float64(937.28)) |
| V9 | fatal rate ratio 1.26 (0.92-1.72) and fatal count ratio 1.24 (0.91-1.70) | PASS |  |
| V10 | all-accident rate ratio 1.0098 (0.9965-1.0232), change -0.35% to +2.32% | PASS |  |
| V11 | benchmark JSON uncertainty section equals recomputation | PASS |  |

### M. 数字 token 与表格一致性（5 项，PASS 5）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| M1 | all key v1 numeric tokens appear in the manuscript | PASS | [] |
| M2 | all abstract numbers appear in the body | PASS | [] |
| M3 | old JPH markers and superseded v1 wording absent | PASS | [] |
| M4 | Table 2 Panel A/B and Table 3 cells carry the checked values | PASS |  |
| M5 | new-rule files exist in stage-3 directory and name v1.2 | PASS |  |

### F. v1.1 小修与门 B v1 修订专项（v1.2 保持）（13 项，PASS 13）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| F1 | References placed after Supplementary material at the end of v1.1 | PASS |  |
| F2 | 13 frozen official files and two Eurostat benchmark extracts in abstract and Data, non-fatal benchmark wording | PASS |  |
| F3 | 2024 report edition citation present in Data | PASS |  |
| F4 | P1-3 rounding identity wording: exact unrounded, reporting precision for published two-decimal values | PASS |  |
| F5 | P1-2 implied ESAW employed-person denominator qualifier in main findings and conclusions | PASS |  |
| F6 | P2-6 log denominator +0.01225 equals +1.23% exponential scale and 1.22% arithmetic fall | PASS | (1.233, 1.217) |
| F7 | P2-3 quoted 904 vs recomputed 903.82 difference 0.18 is rounding of quoted mean | PASS |  |
| F8 | P2-1 Table 2 counterfactual row renamed and 930.9 retained, old row absent | PASS |  |
| F9 | P2-5 2015 cross-measure -44.42% and 2.43 pp appear in text and Table 3 and recompute | PASS |  |
| F10 | P2-9 2020 ESAW standardised rate 719.81 with S4 pointer | PASS |  |
| F11 | P2-2/P2-14 Table 3 note rewritten and points to Subsection 4.7 | PASS |  |
| F12 | P2-7/8/10/11/12/13 wording fixes present and bold Panel/Figure labels absent | PASS |  |
| F13 | v1.2 structure: 139-word abstract, 5,983-word main text, 24 refs and 5 JOS self-cites, 3 tables and 2 figures | PASS | (139, 5983, 24, 5) |

### G. v1.2 小修与门 B v1.1 复评修订专项（10 项，PASS 10）

| 编号 | 检查内容 | 结果 | 细节 |
|---|---|---|---|
| G1 | v1.2 differs from v1.1 on exactly 20 inline lines (5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273) | PASS | [5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273] |
| G2 | P1-1 single-author statements in AI use disclosure and Author contributions, plural and role forms absent | PASS |  |
| G3 | P2-9 plain Keywords and six Declaration labels, bold labels absent | PASS |  |
| G4 | P2-7 abstract ends with numerator and denominator, old dual denominators absent | PASS |  |
| G5 | P2-10 2015 national fatal 2.91 vs EU-27 2.65 (+9.81%), 2023 -22.49%, 2024 -30.00%, Table 3 row 9.81 | PASS |  |
| G6 | P2-2 P5 compares 2023-2024 across five sources and 2025 fatal 87 between the two 2025 national reports (85 men and 2 women) | PASS |  |
| G7 | P2-1 editions agree 118 of 120 cells separated from five-source fatal counts (2024 70 agreed, 2023 disputed) | PASS |  |
| G8 | P2-8 cross-measure understatement up to 15.5 percentage points, old more than 14 absent | PASS |  |
| G9 | P2-4 and P2-11 904 rounds from 903.82 in Results and Table 1 note, old wording absent | PASS |  |
| G10 | P2-5, P2-12, P2-2 stage-2 and P2-14 wording present, old wording absent | PASS |  |

## 三、结论

共 127 项检查，FAIL 0 项，结论 PASS。v1.2 稿的数字、表格与摘要中的关键数值与冻结来源完全一致，v1.2 小修新增的单一作者声明、九个无加粗标签、2015 年国家口径死亡率 2.91 对 EU-27 2.65 的 +9.81% 与 Table 3 第 7 行 9.81、2025 年死亡 87 两件国家报告一致、904 由 903.82 舍入、15.5 个百分点与半数以上 P2 措辞均复算与逐句核对一致，未发现需要改稿的数字不一致。未改 Manuscript_en_v1.2_JOS.md（SHA-256 7665d52d…）、Manuscript_en_v1.1_JOS.md（1749dcaa…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md、原始数据、阶段 2 结果、补充材料、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。
