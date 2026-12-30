import os
pool=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md"
t=open(pool,encoding="utf-8").read()
marker="  - 2026-12-30 22:06 新版手册已读（2026-12-30），已完成第①步退稿根因复盘与锁台账核对"
pos=t.find(marker)
assert pos>=0
end=t.find("\n",pos)
assert end>0
line=t[pos:end]
newsub="  - 2026-12-30 22:05 新版手册已读（2026-12-30），已完成第②步三问重新定刊：首选 Journal of Official Statistics（SAGE 代表 Statistics Sweden 出版，SCIE，JCR Q3 维普 2025，中科院 2025 数学 4 区与新锐 2026 数学 2 区二手，IF 1.0，SAGE 官方 2026-12-30，0 APC 由 Statistics Sweden 承担，scope 直指官方统计生产质量、定义变化与数据发布），备选 Journal of Applied Statistics（Taylor & Francis，SCIE，JCR Q3 统计学 100/170 二手，中科院 2025 数学 4 区，IF 1.1，订阅 0 APC，官方录用率 14%，首决 9 天，外审后首决 101 天），保底 Medicine (Baltimore)（Wolters Kluwer，SCIE，JCR Q2 2024 医学综合 113/336 二手，中科院 2025 医学 4 区，IF 2.0，APC USD 2,250 官方 2026-12-30，约 53.2% 录用率与约 28 天首决，scope 含 Public Health 且不看 novelty 与 impact，启用须补独立外部验证）。Workplace Health & Safety 因官方指南 Use of generative AI is not permitted 明确排除。锁文件 updated 2026-12-30T22:00:40 共 83 条，JOS 与 JAS 0 锁 0 台账，Medicine 0 锁且台账 6 处为计划文字。JOS 5 条、JAS 3 条、Medicine 3 条本刊自引经 cite_verify 与 cite_batch 核验全部 ok，retraction_check 全部 clear。写 阶段3-B-捷克工作事故统计测量审计/目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md（39,857 字节，SHA-256 841dd4ba…，writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS）与 _src/round027_czech/stage3/retreat_r06/ 复核快照与脚本，补登 期刊登记表.md。未改 Manuscript_draft_v0.6.md（SHA-256 9fc52290… 未变）、其他稿件、原始数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成，下一步第③步按 JOS 标准做实质内容升级与英文稿 v1 并建立 论证链自检.md 与 AI使用记录.md。"
if "已完成第②步三问重新定刊" in t:
    print("pool already has step2")
else:
    t=t[:end+1]+newsub+"\n"+t[end+1:]
    open(pool,"w",encoding="utf-8").write(t)
    print("pool updated")

prog=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md"
pt=open(prog,encoding="utf-8").read()
entry="- 2026-12-30 22:05 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。按 R-06 第②步完成 Journal of Public Health JPH-26-2273 退稿后的三问重新定刊与 scope 与读者优先级评估：首选 Journal of Official Statistics（SAGE 代表 Statistics Sweden 与挪威、芬兰统计局出版，ISSN 0282-423X，eISSN 2001-7367，SCIE，SAGE 官方页 2026-12-30 列 SCIE 与 Scopus，维普另列 SSCI，JCR Q3 维普 2025 版，中科院 2025 数学 4 区，新锐 2026 数学 2 区，2026-07-06 二手，非 Top，不在预警名单，SAGE 官方 IF 1.0 与 5 年 1.5，0 APC 由 Statistics Sweden 承担，官方 scope 直指 official statistics production 的 quality aspects、measurement error 与 analytical uses of data，读者为统计机构与官方统计方法研究者，读者优先级最高），备选 Journal of Applied Statistics（Taylor & Francis，ISSN 0266-4763，eISSN 1360-0532，SCIE，JCR Q3 STATISTICS & PROBABILITY 100/170，2026-06-17 二手，中科院 2025 数学 4 区，新锐 2026 数学 4 区，非 Top，无预警，IF 1.1，2025，订阅 0 APC，官方 2026-12-30 录用率 14%，首决 9 天，外审后首决 101 天，接受至上线 21 天，摘要不超过 200 词，正文不超过 20 页，关键词不超过 6 个），保底 Medicine (Baltimore)（Wolters Kluwer，ISSN 0025-7974，eISSN 1536-5964，SCIE，JCR Q2 2024 MEDICINE, GENERAL & INTERNAL 113/336，2026-12-24 二手，中科院 2025 医学 4 区，新锐 2026 医学 4 区，非 Top，2021 年后无预警，IF 2.0，2025 二手，APC USD 2,250，Ovid 官方 2026-12-30 直读，约 53.2% 录用率与约 28 天首决，二手，scope 明列 Public Health 且不看 novelty 与 impact，启用须补独立外部验证）。Workplace Health & Safety 官方 Author Guidelines 2026-12-30 直读写明 Use of generative AI is not permitted，与本稿 AI 使用记录冲突，明确排除且不隐瞒 AI 使用。JPH 已退稿不再投，OEM 与 JOEM 与 Safety Science 因近期同类稿退稿排除，JOMT 为 A 车道 round-025 预留，BMC Public Health 为 round-024 已排，Injury Epidemiology 为 R-01 预留，WORK 已被 round-028 上锁 WOR-26-1516，其余已锁期刊按锁文件全部排除。在投锁快照 updated 2026-12-30T22:00:40，SHA-256 933d4b91…，共 83 条，locked 69，released 14。JOS 与 JAS 均 0 锁 0 台账，Medicine 0 锁且台账 6 处为其他稿件备选或计划文字，无实际投稿记录。本刊自引：JOS 5 条（Ballerini 2025、Smith 2024、Balk 2025、Scholtus 2025、Gootzen 2026），JAS 3 条（Xu 2022、Diop 2024、Yang 2026），Medicine 3 条（Dagnaw 2026、Hsieh 2024、Tsai 2020），全部 cite_verify 与 cite_batch 核验 ok，retraction_check 逐条 clear，retraction_watch 批量检查 2 条未分类已由逐条检查确认 clear。写 阶段3-B-捷克工作事故统计测量审计/目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md（39,857 字节，SHA-256 841dd4ba5966953f82f63bfc63fdc6738ce1a71001b9bee45af84717099ae79f，writing_check 通过，破折号 0，分号 0，省略号 0，AI 腔词无，gate_text FAIL 0 与 WARN 0，writing-gate PASS 防御性命中 0 与 AI 腔 0），写复核脚本与快照 _src/round027_czech/stage3/retreat_r06/r06_lock_ledger_scan.py 与 r06_lock_ledger_check_20261230.json，补登 期刊登记表.md 的 R-06 三档节与两行新刊记录，并在 退稿处理记录_R-06_20261230.md 追加第六节（writing_check 通过，gate_text FAIL 0 与 WARN 0）。未改 Manuscript_draft_v0.6.md（34,789 字节，SHA-256 9fc52290… 未变）、其他稿件、原始数据与阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。下一步第③步按 Journal of Official Statistics 标准做实质内容升级与英文稿 v1，并创建并维护 论证链自检.md 与 AI使用记录.md。\n"
if "已完成 Journal of Public Health JPH-26-2273 退稿后的三问重新定刊" in pt:
    print("progress already has step2")
else:
    if not pt.endswith("\n"): pt+="\n"
    with open(prog,"a",encoding="utf-8",newline="") as f:
        f.write(entry)
    print("progress appended")
