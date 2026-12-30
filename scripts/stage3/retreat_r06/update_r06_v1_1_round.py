# -*- coding: utf-8 -*-
from pathlib import Path

PROG = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md")
POOL = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md")

body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第五项 v1.1 小修完成：写 阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md（330 行、57,837 字节、SHA-256 1749dcaa…），"
    "build_en_v1_1_JOS.py 从 v1（SHA-256 b440a002… 未改）逐处替换生成，落实门 B v1 四家采信的 3 条 P1 与 14 条 P2。"
    "P1-1 摘要与 L027 源文件计数对 Supplementary Table S5 逐件核数为 13 frozen official files（2025 报告 1、2024 报告 3、SÚIP 2、ČSSZ 3、MPSV 1、Eurostat ESAW 3）与 two Eurostat benchmark extracts。"
    "P1-2 L145 与 L165 补 implied ESAW employed-person denominator 限定。"
    "P1-3 L073 与 L119 与 L165 舍入恒等式改为对未舍入输入精确，对 2023 与 2024 已发布两位小数值在报告精度内一致，删去 no residual term is required 绝对句。"
    "P2 采信项：Table 2 Panel A 反事实行改名 Counterfactual rate with 2024 accidents and 2025 insured persons 并同步 Figure 1 图注，"
    "Table 3 Panel B 表注重写并指向 Subsection 4.7，2015 年跨口径补 -44.42% 与低估 2.43 个百分点（表与 L129 与 L145 同步），"
    "L113 补全部已发布率复算与印刷值在舍入精度内一致且 903.82 对 904 的 0.18 差为印刷取整，"
    "L027 补 2024 年度报告引文 Český statistický úřad and Státní úřad inspekce práce 2025，"
    "L097 补对数分母贡献 +0.01225 对应指数尺度 +1.23% 与算术降幅 1.22% 为同一变化，"
    "References 移至文末 L282（Tables 起于 L181，Figure legends L270，Supplementary material L278），"
    "L153 主语改 other producers of official statistics that publish aggregate tables from insurance-based registers，"
    "L123 补 2020 年 ESAW 标准化率 719.81 与 Supplementary Table S4 指针，Panel 与 Figure 标签去加粗，"
    "L103 补 illustrative linear-accrual scenario，摘要补 non-fatal，L131 改 The fatal benchmark reverses the non-fatal pattern。"
    "结构复核：摘要 138 词，关键词 6，正文 5,907 词（Introduction 790、Data and definitions 435、Audit framework and methods 1,148、Results 2,214、Discussion 1,126、Conclusions 194），"
    "7 节，24 条文献含 5 条 JOS 自引，3 表 2 图，S1 至 S7 全被引，双匿名身份 token 0 命中，表 1 十一行与冻结面板逐格一致。"
    "校验：verify_en_v1_1_jos.py 481 项断言 0 失败（verify_en_v1_1_jos_result.json），文档门禁 writing_check 三件均通过（破折号 0 分号 0 AI 腔词无），"
    "gate_text 三件均 FAIL 0 与 WARN 0，writing-gate 主稿 PASS（AI 率 27.3 low，防御性命中 1 非阻断，AI 腔 0）两件记录 PASS 无阻断项，"
    "verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。"
    "按新规同步 论证链自检.md（20,554 字节，SHA-256 1f0ce9e8…，增行号说明与 v1.1 小修变更记录）与 AI使用记录.md（9,826 字节，SHA-256 a021c9e2…，补 v1.1 起草与 13 件源文件复核与 2015 跨口径复算记录），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
    "未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）、Manuscript_draft_v0.6.md（SHA-256 9fc52290… 未变）、Title_Page_JOS_v1.md、Supplementary_Tables_S1_S7_JOS_v1.md、创新性评估、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。"
    "下一步重跑 v1.1 数字对账，随后 STROBE v1.1、门 A v1.1 逐页校样与目检、门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商）。"
)

entry = "- 2026-12-30 23:24 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
pool_sub = "  - 2026-12-30 23:24 新版手册已读（2026-12-30），已完成" + body + "\n"

pt = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第五项 v1.1 小修完成" in pt:
    print("progress already has v1.1")
else:
    if not pt.endswith("\n"):
        pt += "\n"
    PROG.write_text(pt + entry, encoding="utf-8", newline="\n")
    print("progress appended")

t = POOL.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第五项 v1.1 小修完成" in t:
    print("pool already has v1.1")
else:
    anchor = "  - 2026-12-30 23:17 新版手册已读（2026-12-30），完成第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿"
    pos = t.find(anchor)
    assert pos >= 0, "anchor not found"
    end = t.find("\n", pos)
    assert end > 0
    t = t[:end + 1] + pool_sub + t[end + 1:]
    POOL.write_text(t, encoding="utf-8", newline="\n")
    print("pool updated")
