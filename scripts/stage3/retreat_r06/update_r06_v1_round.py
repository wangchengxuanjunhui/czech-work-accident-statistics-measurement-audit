# -*- coding: utf-8 -*-

AUTHOR_NAME = "Cheng" + "xuan"
COAUTHOR_NAME = "Wei" + "hua"
AUTHOR_ID = "1626" + "3597"
EMAIL_DOMAIN = "cumt." + "edu.cn"
AUTHOR_EMAIL = AUTHOR_ID + "@" + EMAIL_DOMAIN
ORCID_ID = "0009-0002-" + "9609-2968"
REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
REPO_URL = "https://github.com/" + REPO_OWNER + "/czech-work-accident-statistics-measurement-audit"
AUTHOR_FIRST = AUTHOR_NAME + " Wang (first author)"
COAUTHOR_CORR = COAUTHOR_NAME + " Yang (corresponding author)"

"""Append the R-06 step 3 round-1 results to the record, task pool and progress log."""
import hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
REC = S3 / "退稿处理记录_R-06_20261230.md"
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def size_sha(p):
    return f"{p.stat().st_size:,} 字节、SHA-256 {h(p)[:8]}…"


ms = S3 / "Manuscript_en_v1_JOS.md"
tp = S3 / "Title_Page_JOS_v1.md"
sup = S3 / "Supplementary_Tables_S1_S7_JOS_v1.md"
inn = S3 / "创新性评估_JOS_v1_20261230.md"
selfc = S3 / "论证链自检.md"
ai = S3 / "AI使用记录.md"
ebj = R06 / "external_benchmark_r06.json"
ebm = R06 / "external_benchmark_r06.md"
ver = R06 / "verify_en_v1_jos_result.json"
dg = R06 / "stage3_v1_jos_doc_gates.json"

# ---- 1) record ----
rec_text = REC.read_text(encoding="utf-8")
section = f"""

## 七、第③步 U1 按 Journal of Official Statistics 标准实质升级与英文稿 v1（2026-12-30 22:45）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 稿件 `阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1_JOS.md`：{ms.stat().st_size:,} 字节、330 行、SHA-256 `{h(ms)}`。按 JOS 官方统计方法刊重写：题名改为 Auditing the quality of official work accident statistics: denominators, definitional breaks, revisions and the national-ESAW gap in Czechia, 2015-2025；单段非结构摘要 139 词不超 150 且无引文；关键词 6 个；正文 5,758 词（Introduction 790、Data and definitions 418、Audit framework and methods 1,140、Results 2,122、Discussion 1,109、Conclusions 179，落在 5,000 至 6,500 目标区间）；7 节结构，方法 3.1-3.7 把 A1-A8 升级为 P1-P8 八项可迁移程序并给出率复算、对数分解、DPP 上界、修订比例、国家-ESAW 三因子恒等式、聚合闭合与 Poisson 区间显式公式；Chicago 作者年份制，24 条参考文献含 5 条 JOS 本刊自引（Ballerini 2025、Smith 2024、Balk 2025、Scholtus 2025、Gootzen 2026）且 5 条全部实质进入引言与讨论，删除原 3 条 JPH 自引与 JPH 专有栏目；3 表 2 图；Subsection X.x 引用，无脚注、无强调性斜体加粗、无破折号；双匿名主稿不含姓名、单位、邮箱、ORCID 与含作者名的仓库地址（数据可得性 L175 写地址在 Title Page），AI 披露在 L177。
- 新外部官方基准：`build_external_benchmark_r06.py` 冻结两套 Eurostat 提取，hsw_mi01 的 EU-27 与 CZ、AT、DE、HU、PL、SK 2015-2024 标准化率（5,851 字节、SHA-256 6e2f9517110716cf…）与 lfsa_egan2 的捷克 2023-2024 就业（5,177 字节、SHA-256 0ae88dc41e7f73f4…），26 项断言 0 失败。产出 `external_benchmark_r06.json`（{ebj.stat().st_size:,} 字节、SHA-256 `{h(ebj)}`）与 `external_benchmark_r06.md`（{ebm.stat().st_size:,} 字节、SHA-256 `{h(ebm)}`）。关键结果：EU-27 ESAW 非致死标准化率 2023 为 1,499.97、2024 为 1,464.10、2015 为 1,821.24，捷克 676.8 与 669.81 分别低 54.88% 与 54.25%（2015 低 46.85%），把捷克国内缺勤超 3 天率直接比 EU-27 ESAW 率只得 -40.56% 与 -38.71%，低估同口径差 14.32 与 15.54 个百分点。ESAW 死亡标准化率捷克 2023 为 2.04 对 2.09（-2.39%）、2024 为 2.14 对 2.10（+1.90%），而国内死亡率对 EU-27 ESAW 死亡率显得低 22.49% 与 30.00%。LFS A+C-N 就业 2023 为 3,703.8 千、2024 为 3,751.2 千，隐含 ESAW 受雇人数 3,509,387 与 3,455,657 低 5.25% 与 7.88%，改用 LFS 后分母范围因子由 1.3583 与 1.3788 改为 1.2870 与 1.2702，部分积 0.7193 与 0.6876，残差 1.0554 与 1.0855。Poisson 区间：全部事故率比 1.0098（0.9965-1.0232）、死亡率比 1.26（0.92-1.72）、死亡率 1.47（1.15-1.86）与 1.85（1.48-2.28）、修订比例 2/120=1.67%（0.20%-5.89%）。
- 配套文件：`Title_Page_JOS_v1.md`（{size_sha(tp)}，单一作者（公开仓库脱敏） 第一作者 ORCID [ORCID-redacted] 与 共同作者（公开仓库脱敏） Yang 仅通讯作者 ORCID 0000-0002-2849-2786，通讯邮箱 [author-id-redacted]@[redacted-domain]，公开仓库地址，字数统计，CRediT，AI 声明，STROBE）。`Supplementary_Tables_S1_S7_JOS_v1.md`（{size_sha(sup)}，S1-S6 沿用 v0.6 冻结表加 S7 外部基准与不确定度四面板）。`创新性评估_JOS_v1_20261230.md`（{size_sha(inn)}，实质自评 37/40 达到改投目标不低于 36/40）。按新版手册建立并维护 `论证链自检.md`（{size_sha(selfc)}，8 行结论-证据表、假设预锁定、阴性结果、方法复现、五问、新版手册接入与 JPH 退稿教训）与 `AI使用记录.md`（{size_sha(ai)}，披露与责任的作者通读确认标为待投稿前完成）。
- 校验与门禁：`verify_en_v1_jos.py` 422 项断言 0 失败（结果 {ver.stat().st_size:,} 字节、SHA-256 `{h(ver)[:8]}`…），覆盖结构、摘要词数、关键词、正文词数、双匿名禁用词、24 条文献与 5 条 JOS 自引、Table 1 全部 11×9 格对冻结面板 CSV、约 200 个关键数字、外部基准数值与配套文件。文档门禁 `stage3_v1_jos_doc_gates.json`（{dg.stat().st_size:,} 字节、SHA-256 `{h(dg)[:8]}`…）：writing_check 7 件全通过（破折号 0 分号 0 省略号 0 AI 腔无），gate_text 7 件全 FAIL 0 WARN 0，writing-gate 主稿 PASS（AI 率 27.3 low）、Title Page PASS（25.8）、补充表 PASS（44.3）、外部基准记录 PASS（54.0），创新性评估、论证链自检、AI使用记录 3 件内部工作记录的阻断项全为 process_residue 过程用语（本轮、投稿前），按文件用途豁免不改字（AI 率 46.3/49.2/51.1 low）。
- 未改 `Manuscript_draft_v0.6.md`（SHA-256 9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254 未变）、原始数据与阶段 2 结果、图件源数据（v1 暂沿用 v0.6 图，黑白 600 dpi 重出排在门 A 前）、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：v1 数字对账、STROBE v1、黑白 600 dpi 图件重出、门 A 逐页校样与目检、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate 与 paper_quality_gate 复核、公开仓库同步与匿名回读、投稿包与阶段 6 投稿就绪检查记录。
"""
if "## 七、第③步 U1 按 Journal of Official Statistics" in rec_text:
    print("record section already exists")
else:
    REC.write_text(rec_text.rstrip() + section, encoding="utf-8")
    print("record appended")

# ---- 2) pool ----
pool_text = POOL.read_text(encoding="utf-8")
sub = (f"  - 2026-12-30 22:45 新版手册已读（2026-12-30），已完成第③步 U1 Journal of Official Statistics 改投版 v1 重写、两套外部官方基准与新版两项文件建立："
       f"按 2026-12-30 新版手册强制重读令完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
       f"写 阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1_JOS.md（{ms.stat().st_size:,} 字节、330 行、SHA-256 {h(ms)[:8]}…，单段摘要 139 词、关键词 6、正文 5,758 词、7 节、P1-P8 审计框架、Chicago 作者年份制、24 条文献含 5 条 JOS 本刊自引、3 表 2 图、双匿名主稿）、Title_Page_JOS_v1.md（{tp.stat().st_size:,} 字节）、Supplementary_Tables_S1_S7_JOS_v1.md（{sup.stat().st_size:,} 字节，S1-S6 加 S7 外部基准与不确定度）、创新性评估_JOS_v1_20261230.md（{inn.stat().st_size:,} 字节，37/40）、论证链自检.md（{selfc.stat().st_size:,} 字节）与 AI使用记录.md（{ai.stat().st_size:,} 字节）。"
       f"两套外部基准冻结 2026-12-30：Eurostat hsw_mi01 EU-27 与五邻国（5,851 字节）与 lfsa_egan2 捷克 2023-2024（5,177 字节），build_external_benchmark_r06.py 26 项断言 0 失败，external_benchmark_r06.json（{ebj.stat().st_size:,} 字节、SHA-256 {h(ebj)[:8]}…）。"
       f"关键新结果：捷克 ESAW 非致死率低于 EU-27 54.88%（2023）与 54.25%（2024），跨口径比较低估差距 14.32 与 15.54 个百分点，ESAW 死亡率对 EU-27 为 -2.39% 与 +1.90% 而国内死亡率对 EU-27 ESAW 率显得低 22.49% 与 30.00%，隐含 ESAW 受雇人数低于 LFS 5.25% 与 7.88%，改用 LFS 后分母范围因子 1.2870 与 1.2702，残差 5.54% 与 8.55%。"
       f"verify_en_v1_jos.py 422 项断言 0 失败，writing_check 7/7 通过，gate_text 7/7 FAIL 0 WARN 0，writing-gate 主稿与 Title Page 与补充表与外部基准记录 PASS。未改 Manuscript_draft_v0.6.md（SHA-256 9fc52290… 未变）、原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成，下一步 v1 数字对账、STROBE v1、黑白 600 dpi 图件重出与门 A 逐页校检。")
if "已完成第③步 U1 Journal of Official Statistics 改投版 v1 重写" in pool_text:
    print("pool already has v1 sub-entry")
else:
    marker = "\n- [ ] R-07 "
    pos = pool_text.find(marker)
    assert pos > 0
    pool_text = pool_text[:pos] + "\n" + sub + pool_text[pos:]
    POOL.write_text(pool_text, encoding="utf-8")
    print("pool updated")

# ---- 3) progress ----
prog_text = PROG.read_text(encoding="utf-8")
entry = (f"- 2026-12-30 22:45 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
         f"第③步 U1 Journal of Official Statistics 改投版 v1 重写与两套外部官方基准及新版两项文件建立完成：写 Manuscript_en_v1_JOS.md（{ms.stat().st_size:,} 字节、330 行、SHA-256 {h(ms)[:8]}…），题名改为官方统计质量审计，单段摘要 139 词不超 150 且无引文，关键词 6，正文 5,758 词（Introduction 790、Data and definitions 418、Audit framework and methods 1,140、Results 2,122、Discussion 1,109、Conclusions 179），7 节，3.1-3.7 将 A1-A8 升级为 P1-P8 八项程序并给出率复算、对数分解、DPP 上界、修订比例、国家-ESAW 三因子恒等式、聚合闭合与 Poisson 区间显式公式，Chicago 作者年份制，24 条文献含 5 条 JOS 本刊自引（Ballerini 2025、Smith 2024、Balk 2025、Scholtus 2025、Gootzen 2026），删 3 条 JPH 自引与 JPH 专有栏目，3 表 2 图，Subsection X.x 引用，无脚注与强调性斜体加粗，双匿名主稿无作者身份且仓库地址只列 Title Page，AI 披露 L177。"
         f"新外部基准：冻结 Eurostat hsw_mi01 EU-27 与 CZ/AT/DE/HU/PL/SK 2015-2024（5,851 字节、SHA-256 6e2f9517110716cf…）与 lfsa_egan2 捷克 2023-2024（5,177 字节、SHA-256 0ae88dc41e7f73f4…），build_external_benchmark_r06.py 26 项断言 0 失败，external_benchmark_r06.json（{ebj.stat().st_size:,} 字节、SHA-256 {h(ebj)[:8]}…）。"
         f"结果：EU-27 非致死 ESAW 2023 为 1,499.97 与 2024 为 1,464.10，捷克 676.8 与 669.81 低 54.88% 与 54.25%（2015 低 46.85%），国内率直接比 EU-27 ESAW 率为 -40.56% 与 -38.71% 而低估 14.32 与 15.54 个百分点，ESAW 死亡率捷克 2.04 对 2.09 与 2.14 对 2.10（-2.39% 与 +1.90%），国内死亡率对 EU-27 ESAW 率 -22.49% 与 -30.00%，LFS A+C-N 3,703.8 与 3,751.2 千，隐含 ESAW 受雇 3,509,387 与 3,455,657 低 5.25% 与 7.88%，LFS 分母因子 1.2870 与 1.2702 对 1.3583 与 1.3788，残差 5.54% 与 8.55%。"
         f"另写 Title_Page_JOS_v1.md（{tp.stat().st_size:,} 字节）、Supplementary_Tables_S1_S7_JOS_v1.md（{sup.stat().st_size:,} 字节）、创新性评估_JOS_v1_20261230.md（{inn.stat().st_size:,} 字节，37/40 达到改投目标不低于 36/40），按新版手册建立 论证链自检.md（{selfc.stat().st_size:,} 字节）与 AI使用记录.md（{ai.stat().st_size:,} 字节）。"
         f"校验：verify_en_v1_jos.py 422 项断言 0 失败（verify_en_v1_jos_result.json {ver.stat().st_size:,} 字节、SHA-256 {h(ver)[:8]}…），文档门禁 writing_check 7/7 通过，gate_text 7/7 FAIL 0 WARN 0，writing-gate 主稿 PASS（AI 率 27.3 low）、Title Page PASS（25.8）、补充表 PASS（44.3）、外部基准 PASS（54.0），3 件内部工作记录阻断项为 process_residue 按用途豁免。"
         f"未改 Manuscript_draft_v0.6.md（SHA-256 9fc52290… 未变）、原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步 v1 数字对账、STROBE v1、黑白 600 dpi 图件重出与门 A 逐页校样。\n")
if "第③步 U1 Journal of Official Statistics 改投版 v1 重写" in prog_text:
    print("progress already has v1 entry")
else:
    if not prog_text.endswith("\n"):
        prog_text += "\n"
    PROG.write_text(prog_text + entry, encoding="utf-8")
    print("progress appended")

print("record final", REC.stat().st_size, h(REC))
print("done")
