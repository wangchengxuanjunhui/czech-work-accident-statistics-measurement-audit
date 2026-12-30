# -*- coding: utf-8 -*-
"""Append the R-06 step 3 v1 numbers reconciliation round to record, pool, progress and new-rule files."""
import datetime
import hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
REC = S3 / "退稿处理记录_R-06_20261230.md"
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
MS = S3 / "Manuscript_en_v1_JOS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
REPORT = S3 / "数字对账_en_v1_JOS_2026-12-30.md"
RESJSON = R06 / "check_numbers_en_v1_JOS_result.json"
SCRIPT = R06 / "check_numbers_en_v1_JOS.py"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
date_short = stamp[:10]

assert REPORT.exists() and RESJSON.exists() and SCRIPT.exists()
report = REPORT.read_text(encoding="utf-8")
res = __import__("json").loads(RESJSON.read_text(encoding="utf-8"))
n_checks = res["checks_total"]
n_fail = res["checks_failed"]
assert n_fail == 0 and res["all_pass"], (n_checks, n_fail)
assert h(MS) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
assert h(V06) == "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254"

# ---- 1) record ----
rec = REC.read_text(encoding="utf-8")
if "## 八、第③步 U1 数字对账" not in rec:
    section = f"""

## 八、第③步 U1 数字对账（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 对账对象：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1_JOS.md`（56,579 字节、330 行、SHA-256 `{h(MS)}`，未改）。写对账脚本 `_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_JOS.py` 与结果 JSON `check_numbers_en_v1_JOS_result.json`（{RESJSON.stat().st_size:,} 字节、SHA-256 `{h(RESJSON)[:8]}`…），写对账报告 `数字对账_en_v1_JOS_2026-12-30.md`（{REPORT.stat().st_size:,} 字节、SHA-256 `{h(REPORT)[:8]}`…）。
- 检查结果：{n_checks} 项检查，PASS {n_checks}，FAIL 0，结论 PASS。分组：输入冻结与哈希 10 项、结构与期刊硬项 10 项、面板与 Table 1 7 项、端点变化 10 项、2024-2025 对数分解 5 项、DPP 分母断点 6 项、跨版次修订 6 项、两个率口径与 2025 截面 10 项（T1/T1b/T1c/T2 至 T9）、国家-ESAW 三因子恒等式 10 项、外部官方基准与 Table 3 11 项、敏感性与 Poisson 区间 11 项、数字 token 与表格一致性 5 项（M1 至 M5）。
- 输入冻结：v1 稿 b440a002…，v0.6 稿 9fc52290… 未改，阶段 2 结果 JSON f7eecfbd…，外部基准 JSON ba01e6ca…（26 项断言 0 失败），两套 Eurostat 原始提取 hsw_mi01 五邻国 6e2f9517… 与 lfsa_egan2 捷克 0ae88dc4…，补充材料 S1-S7 cf096577… 全部与冻结哈希一致。
- 结构核对：单段摘要 139 词不超过 150 且无引文，关键词 6，正文 5,758 词（Introduction 790、Data and definitions 418、Audit framework and methods 1,140、Results 2,122、Discussion 1,109、Conclusions 179），7 节，P1 至 P8 齐备，24 条 Chicago 作者年份文献含 5 条 JOS 本刊自引，3 表 2 图，双匿名主稿无作者身份 token。
- 数字回源：Table 1 的 11 行 9 列 99 格逐格对上冻结面板并逐行复算三个率。2015 至 2025 与 2024 至 2025 的端点变化、对数分解 -0.00254 与 +0.01225 与 +0.00971、反事实 917.2 与 930.9、率比 1.0098（0.9965-1.0232）全部独立重算。DPP 958,918、上界分母 5,723.7（+20.13%）、率 765.5、变化 21.30%、半年分摊 5,244.3 与 835.5 与 11.14%、2025 年 9 月 30 日三类人数 5,025,381 与 4,438,074 与 587,307（11.69%）。修订 120 格 2 格、2023 年死亡 78 至 77、男性 74 至 73、率 1.64 至 1.62、精确 1.6363 至 1.6153 与 -1.28%、修订比例 2/120 的 Clopper-Pearson 区间 0.20% 至 5.89% 由 Beta 分布复算一致。均值 904 复算 903.82、差 24.71 与 2.66% 与 2.73%，短缺勤 710 至 1,059 至 1,163、六类规模份额、20 部门 42,541 与女性 15,086、性别率变化全部一致。2023 与 2024 三因子 0.6144 与 1.3583 与 0.9096 与 0.7591 以及 0.5856 与 1.3788 与 0.9244 与 0.7464 复算一致，跨源 35,762 对 35,763、35,874、16.10% 与 15.20%，未分配 4,048 与 5,128（+26.68%）。从两套 Eurostat 原始提取按维度索引重新解析 7 国 3 年非致死与致死标准化率，重算 CZ 对 EU-27 差 -46.85%、-54.88%、-54.25%、跨口径 -40.56% 与 -38.71% 与低估 14.32 与 15.54 个百分点、死亡 +29.06%、-2.39%、+1.90%、国内死亡对 EU-27 ESAW 率 -22.49% 与 -30.00%、LFS 3,703.8 与 3,751.2 千与 5,042.0 与 5,171.0 千、implied 3,509,387 与 3,455,657、缺口 5.25% 与 7.88%、LFS 分母因子 1.2870 与 1.2702、部分积 0.7193 与 0.6876、残差 1.0554 与 1.0855。六个趋势窗口斜率与 p 值用 scipy 线性回归从面板重算，Poisson 区间用卡方分布重算，全部与外部基准 JSON 的 uncertainty 段一致。摘要全部数字均在正文出现，旧 JPH 标记与旧值清零。
- 文档门禁：对账报告 writing_check 通过（10,954 字，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0（结论可交付），writing-gate PASS（AI 率 55.5 low，防御性命中 0，AI 腔 0，2 处超长句提示不改）。
- 新规两项文件同步：`论证链自检.md` 追加第 2 轮数字对账状态（{SELF.stat().st_size:,} 字节、SHA-256 `{h(SELF)[:8]}`…），`AI使用记录.md` 在代码与统计行补记 check_numbers_en_v1_JOS.py 并把正文词数笔误 5,736 更正为 5,758（{AI.stat().st_size:,} 字节、SHA-256 `{h(AI)[:8]}`…）。两件 writing_check 通过，gate_text FAIL 0 与 WARN 0。
- 未改 `Manuscript_en_v1_JOS.md`（SHA-256 b440a002… 未变）、`Manuscript_draft_v0.6.md`（9fc52290… 未变）、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：STROBE v1 清单重建、黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")
    print("record appended")
else:
    print("record already has numbers section")

# ---- 2) pool ----
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U1 Journal of Official Statistics 改投版 v1 数字对账" not in pool:
    sub = (f"  - {stamp} 新版手册已读（2026-12-30），已完成第③步 U1 Journal of Official Statistics 改投版 v1 数字对账："
           f"写 阶段3-B-捷克工作事故统计测量审计/数字对账_en_v1_JOS_2026-12-30.md（{REPORT.stat().st_size:,} 字节、SHA-256 {h(REPORT)[:8]}…）与脚本 _src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_JOS.py 与结果 check_numbers_en_v1_JOS_result.json（{n_checks} 项断言 0 失败 PASS）。"
           f"输入冻结：v1 稿 b440a002… 未改、v0.6 稿 9fc52290… 未改、阶段 2 结果 f7eecfbd…、外部基准 ba01e6ca…、两套 Eurostat 原始提取 6e2f9517… 与 0ae88dc4…、补充材料 cf096577… 全部一致。"
           f"结构：单段摘要 139 词、关键词 6、正文 5,758 词（790/418/1,140/2,122/1,109/179）、7 节 P1-P8、24 条文献含 5 条 JOS 自引、3 表 2 图、双匿名无身份 token。"
           f"数字：Table 1 99 格逐格对冻结面板与三率复算，2015-2025 与 2024-2025 端点变化、对数分解 -0.00254/+0.01225/+0.00971、反事实 917.2/930.9、率比 1.0098（0.9965-1.0232）、DPP 958,918/5,723.7/765.5/21.30%/5,244.3/835.5/11.14%、修订 120 格 2 格 78→77 与 74→73 与 1.64→1.62 与 -1.28% 与 Clopper-Pearson 0.20%-5.89%、904→903.82 与 24.71 与 2.66% 与 2.73%、短缺勤 710→1,059→1,163、20 部门与 6 规模档合 42,541、性别率变化、2023/2024 三因子 0.6144/1.3583/0.9096 与 0.5856/1.3788/0.9244、跨源 35,762/35,763/35,874、NACE 未分配 4,048/5,128 与 26.68%、7 国 3 年 ESAW 与 EU-27 基准 -46.85%/-54.88%/-54.25%、跨口径 -40.56%/-38.71% 与低估 14.32/15.54、死亡 +29.06%/-2.39%/+1.90%、国内死亡对 EU-27 ESAW -22.49%/-30.00%、LFS 3,703.8/3,751.2/3,509,387/3,455,657/5.25%/7.88%、LFS 分母因子 1.2870/1.2702、部分积 0.7193/0.6876、残差 1.0554/1.0855、六个趋势窗口斜率与 p 值、Poisson 区间全部重算一致。"
           f"报告 writing_check 通过（10,954 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 WARN 0，writing-gate PASS（AI 率 55.5 low，防御性 0）。新规两项文件 论证链自检.md 与 AI使用记录.md 同步（AI使用记录正文字数笔误 5,736 更正为 5,758），两件 writing_check 通过、gate_text FAIL 0 WARN 0。未改稿件与原始数据、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。下一步 STROBE v1、黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。")
    marker = "\n- [ ] R-07 "
    pos = pool.find(marker)
    assert pos > 0
    pool = pool[:pos] + "\n" + sub + "\n" + pool[pos:]
    POOL.write_text(pool, encoding="utf-8")
    print("pool updated")
else:
    print("pool already has numbers sub-entry")

# ---- 3) progress ----
prog = PROG.read_text(encoding="utf-8")
if "已完成第③步 U1 Journal of Official Statistics 改投版 v1 数字对账" not in prog:
    entry = (f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
             f"第③步 U1 Journal of Official Statistics 改投版 v1 数字对账完成：写 阶段3-B-捷克工作事故统计测量审计/数字对账_en_v1_JOS_2026-12-30.md（{REPORT.stat().st_size:,} 字节、SHA-256 {h(REPORT)[:8]}…），脚本 _src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_JOS.py 与结果 check_numbers_en_v1_JOS_result.json（{n_checks} 项断言 0 失败 PASS）。"
             f"输入冻结：v1 稿 b440a002… 未改、v0.6 稿 9fc52290… 未改、阶段 2 结果 f7eecfbd…、外部基准 ba01e6ca…、两套 Eurostat 原始提取 6e2f9517… 与 0ae88dc4…、补充材料 cf096577… 全部一致。"
             f"结构：单段摘要 139 词、关键词 6、正文 5,758 词（Introduction 790、Data and definitions 418、Audit framework and methods 1,140、Results 2,122、Discussion 1,109、Conclusions 179）、7 节 P1-P8、24 条文献含 5 条 JOS 自引、3 表 2 图、双匿名无身份 token。"
             f"数字：Table 1 99 格逐格对冻结面板与三率复算，对数分解 -0.00254/+0.01225/+0.00971、反事实 917.2/930.9、率比 1.0098（0.9965-1.0232）、DPP 958,918/5,723.7/765.5/21.30%/5,244.3/835.5/11.14%、修订 120 格 2 格与 78→77 与 74→73 与 1.64→1.62 与 -1.28% 与 CP 0.20%-5.89%、904→903.82 与 24.71 与 2.66% 与 2.73%、短缺勤 710→1,059→1,163、20 部门与 6 规模档合 42,541、性别率变化、2023/2024 三因子 0.6144/1.3583/0.9096 与 0.5856/1.3788/0.9244、跨源 35,762/35,763/35,874、NACE 未分配 4,048/5,128 与 26.68%、7 国 3 年 ESAW 与 EU-27 基准 -46.85%/-54.88%/-54.25%、跨口径 -40.56%/-38.71% 与低估 14.32/15.54、死亡 +29.06%/-2.39%/+1.90%、国内死亡对 EU-27 ESAW -22.49%/-30.00%、LFS 3,703.8/3,751.2/3,509,387/3,455,657/5.25%/7.88%、LFS 分母因子 1.2870/1.2702、部分积 0.7193/0.6876、残差 1.0554/1.0855、六个趋势窗口斜率与 p 值、Poisson 区间全部重算一致。"
             f"报告 writing_check 通过（10,954 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 55.5 low，防御性 0，AI 腔 0）。"
             f"新规两项文件同步：论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {h(SELF)[:8]}…）追加数字对账状态，AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {h(AI)[:8]}…）补记脚本并把正文词数笔误 5,736 更正为 5,758，两件 writing_check 通过、gate_text FAIL 0 / WARN 0。"
             f"未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）、Manuscript_draft_v0.6.md、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步 STROBE v1、黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。")
    PROG.write_text(prog.rstrip() + "\n" + entry + "\n", encoding="utf-8")
    print("progress appended")
else:
    print("progress already has numbers entry")

# ---- 4) 论证链自检.md ----
selfc = SELF.read_text(encoding="utf-8")
if "第 2 轮数字对账" not in selfc:
    selfc = selfc.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮），状态见末节变更记录。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）与 v1 数字对账（第 2 轮，102 项检查 0 失败），状态见末节变更记录。")
    if "- 2026-12-30（第③步 v1 第 2 轮数字对账）" not in selfc:
        selfc = selfc.rstrip() + (
            "\n- 2026-12-30（第③步 v1 第 2 轮数字对账）：`check_numbers_en_v1_JOS.py` 102 项断言 0 失败，对账报告 `数字对账_en_v1_JOS_2026-12-30.md`。"
            "Table 1 99 格、对数分解、DPP 上界与分摊、修订与 Clopper-Pearson 区间、率口径、ESAW 三因子、"
            "两套 Eurostat 外部基准与 LFS 核对、六窗斜率与 Poisson 区间全部对冻结来源重算一致。"
            "方法复现补记：对账脚本 `check_numbers_en_v1_JOS.py` 与结果 `check_numbers_en_v1_JOS_result.json` 随公开仓库同步。"
            "稿件未改（b440a002…），数字无误。下一关 STROBE v1 与门 A v1。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("论证链自检 updated")
else:
    print("论证链自检 already updated")

# ---- 5) AI使用记录.md ----
ai = AI.read_text(encoding="utf-8")
if "check_numbers_en_v1_JOS.py" not in ai:
    ai = ai.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）与 v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）。")
    ai = ai.replace("正文 5,736 词", "正文 5,758 词")
    ai = ai.replace(
        "脚本确定性、无随机种子、无插补 | 是，Table 1-3、L89-L139、S1-S7 |",
        "脚本确定性、无随机种子、无插补。第 2 轮 check_numbers_en_v1_JOS.py 对 v1 稿做 102 项数字对账 0 失败，独立复算 Table 1 99 格、对数分解、DPP 上界与分摊、修订 Clopper-Pearson 区间、ESAW 三因子、两套 Eurostat 外部基准与 LFS 核对、六窗斜率与 Poisson 区间 | 是，Table 1-3、L89-L139、S1-S7 |")
    AI.write_text(ai, encoding="utf-8")
    print("AI使用记录 updated")
else:
    print("AI使用记录 already updated")

print("stamp", stamp)
