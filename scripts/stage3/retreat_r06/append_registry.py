import os, hashlib
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\期刊登记表.md"
t=open(p,encoding="utf-8").read()
add = """

## 2026-12-30 候选补登（退稿处理车道 R-06 改投三档）

> 用途：退稿处理车道 R-06（阶段3-B-捷克工作事故统计测量审计，捷克 ČSÚ 工作事故与 DPN 2015 至 2025 测量审计）原投 Journal of Public Health 于 2026-12-30 编辑初筛直接退稿（JPH-26-2273，根因 G 类第 6 例兼 A 类与 C 类）。三档定为首选 Journal of Official Statistics、备选 Journal of Applied Statistics、保底 Medicine (Baltimore)（Medicine 已登记）。定刊记录见 论文流水线/阶段3-B-捷克工作事故统计测量审计/目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md。来源为 2026-12-30 官方页面直读与二手，二手项已标待核。

| 刊名 | 出版方 | 收录库 | JCR 分区 | 中科院分区 | 是否 Top | 最新 IF（年度） | APC | 审稿周期 | 核验日期 | 状态 |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal of Official Statistics | SAGE（代表 Statistics Sweden，与 Statistics Norway、Statistics Finland 合作），ISSN 0282-423X，eISSN 2001-7367 | SCIE（SAGE 官方期刊页 2026-12-30 列 SCIE 与 Scopus，维普另列 SSCI） | Q3（维普 2025 版） | 中科院 2025 数学 4 区，新锐 2026 数学 2 区（xuezhice 与 xueshu 2026-07-06 二手） | 否（不在预警名单，xueshu 2026-07-06 二手） | 1.0（SAGE 官方指标页 2026-12-30 直读），5 年 1.5 | 0 APC（SAGE 指南 2026-12-30 直读：出版费由 Statistics Sweden 承担，SCB 2025-09-22 记投稿评审发表均不收费） | 官方未公布，LetPub 网友记平均大于 12 周或约稿，crushsci 5 篇样本 144 至 358 天（2026-09-03 二手） | 2026-12-30 | 已核（官方页面直读，分区与周期二手待核） |
| Journal of Applied Statistics | Taylor & Francis（Routledge），ISSN 0266-4763，eISSN 1360-0532 | SCIE（xueshu 2026-06-17 二手） | Q3（STATISTICS & PROBABILITY 100/170，ablesci 与 xueshu 2026-06-17 二手） | 中科院 2025 数学 4 区，新锐 2026 数学 4 区（xuezhice 2026-10-10 二手） | 否（2020 至 2026 无预警，xuezhice 2026） | 1.1（2025 二手） | 订阅路线 0 APC，可选 Open Select 约 GBP 1,788 或 USD 2,950（二手待核） | 录用率 14%，首决平均 9 天，外审后首决平均 101 天，接受到上线平均 21 天（T&F 官网 2026-12-30 直读） | 2026-12-30 | 已核（官网指标直读，分区二手待核） |

- 2026-12-30 补注（R-06 三档与排除）：Journal of Official Statistics 与 Journal of Applied Statistics 在投锁均 0 条，投稿台账均 0 行。Medicine (Baltimore) 在投锁 0 条，台账 6 处字面命中为其他稿件备选或计划文字，无实际投稿记录。Workplace Health & Safety 官方 Author Guidelines 2026-12-30 直读写明 Use of generative AI is not permitted，与本稿 AI 使用记录冲突，R-06 不列三档。R-06 三刊自引均已核验：JOS 5 条，JAS 3 条，Medicine 3 条，cite_verify 全部 ok，retraction_check 全部 clear。Journal of Official Statistics、Journal of Applied Statistics、Medicine、Workplace Health & Safety 在锁文件 updated 2026-12-30T22:00:40 共 83 条（locked 69，released 14）下复核，见 r06_lock_ledger_check_20261230.json。
"""
if "## 2026-12-30 候选补登（退稿处理车道 R-06 改投三档）" in t:
    print("already exists")
else:
    with open(p,"a",encoding="utf-8",newline="") as f:
        f.write(add)
    print("appended")
