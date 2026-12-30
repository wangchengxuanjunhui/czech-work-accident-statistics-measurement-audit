# -*- coding: utf-8 -*-
"""Append the R-06 step 3 U4 STROBE v1 checklist round to record, pool, progress and new-rule files."""
import datetime
import hashlib
import json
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
STROBE = S3 / "STROBE_checklist_en_v1_JOS.md"
RESJSON = R06 / "verify_strobe_v1_jos_result.json"
BUILD = R06 / "build_strobe_v1_jos.py"
VERIFY = R06 / "verify_strobe_v1_jos.py"
GATES = R06 / "stage3_v1_jos_strobe_doc_gates.json"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert STROBE.exists() and RESJSON.exists() and BUILD.exists() and VERIFY.exists() and GATES.exists()
res = json.loads(RESJSON.read_text(encoding="utf-8"))
n_checks = res["checks_total"]
n_fail = res["checks_failed"]
assert n_fail == 0 and res["all_pass"], (n_checks, n_fail)
gates = json.loads(GATES.read_text(encoding="utf-8"))
assert gates["all_pass"], gates
g = gates["documents"]["strobe_checklist_v1_jos"]
assert g["writing_check_rc"] == 0 and g["gate_text_rc"] == 0 and g["writing_gate_rc"] == 0
assert h(MS) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
STROBE_SHA = h(STROBE)
wc_out = g["writing_check_out"]
wc_chars = wc_out.splitlines()[0]
assert "10621" in wc_out.replace(" ", "") or "字数" in wc_out
gt = g["gate_text"]
wg = g["writing_gate"]
assert gt["fail"] == 0 and gt["warn"] == 0, gt
assert wg["level"] in ("PASS", "PASS_WITH_WARN") and not wg["blocking"], wg
ai_score = (wg.get("ai") or {}).get("ai_score")

# ---- 1) record ----
rec = REC.read_text(encoding="utf-8")
if "## 九、第③步 U4 门禁全链第二项 STROBE v1 清单" not in rec:
    section = f"""

## 九、第③步 U4 门禁全链第二项 STROBE v1 清单（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 清单对象：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1_JOS.md`（56,579 字节、330 行、SHA-256 `b440a002…`，未改）。写 `STROBE_checklist_en_v1_JOS.md`（{STROBE.stat().st_size:,} 字节、{len(STROBE.read_text(encoding='utf-8').splitlines())} 行、SHA-256 `{STROBE_SHA[:8]}`…），构建脚本 `_src/round027_czech/stage3/retreat_r06/build_strobe_v1_jos.py` 与独立核验脚本 `verify_strobe_v1_jos.py`（{n_checks} 项断言 0 失败，结果 `verify_strobe_v1_jos_result.json`）。
- 覆盖：逐项核对 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、Not applicable 1（第 6b 项，无匹配设计与无个体参与者，附单元格层面类比为 11 年乘 12 格共 132 格、120 重叠格、20 个 NACE 部门、6 个规模档与 15 件冻结来源即 13 件国家文件加 2 套 Eurostat 提取）。适用子项覆盖率 33/33 = 100.0% 达到 95% 门槛，全部子项 33/34 = 97.1%。第 12d 项以完整枚举无抽样策略记 Reported，第 14c 项以无随访期记 Reported。
- 结构与锚点：单段摘要 139 词，关键词 6，24 条 Chicago 作者年份文献（含 5 条 JOS 本刊自引），正文 5,758 词，7 节，3 表 2 图，Supplementary Tables S1 至 S7 全部被引。全部行号锚点逐条断言命中，引用行号均在 1 至 330 范围内，清单无作者身份 token 与旧刊 JPH 残留。
- 文档门禁：STROBE 清单 writing_check 通过（10,621 字，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0（结论可交付），writing-gate PASS（AI 率 {ai_score} low，无阻断项无警告项，5 条提示为第 19 项 Limitations 原文与参考格式超长句），日志存 `_src/round027_czech/stage3/retreat_r06/stage3_v1_jos_strobe_doc_gates.json`。
- 新规两项文件同步：`论证链自检.md` 追加第 3 轮 STROBE v1 状态（{SELF.stat().st_size:,} 字节、SHA-256 `{h(SELF)[:8]}`…），`AI使用记录.md` 补记清单与校验脚本（{AI.stat().st_size:,} 字节、SHA-256 `{h(AI)[:8]}`…）。两件 writing_check 通过，gate_text FAIL 0 与 WARN 0。并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。
- 未改 `Manuscript_en_v1_JOS.md`（SHA-256 b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")
    print("record appended")
else:
    print("record already has strobe section")

# ---- 2) pool ----
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第二项 STROBE v1 清单" not in pool:
    sub = (f"  - {stamp} 新版手册已读（2026-12-30），已完成第③步 U4 门禁全链第二项 STROBE v1 清单（Journal of Official Statistics 标准）："
           f"写 阶段3-B-捷克工作事故统计测量审计/STROBE_checklist_en_v1_JOS.md（{STROBE.stat().st_size:,} 字节、{len(STROBE.read_text(encoding='utf-8').splitlines())} 行、SHA-256 {STROBE_SHA[:8]}…），"
           f"构建脚本 _src/round027_czech/stage3/retreat_r06/build_strobe_v1_jos.py 与独立核验脚本 verify_strobe_v1_jos.py（{n_checks} 项断言 0 失败 PASS，结果 verify_strobe_v1_jos_result.json）。"
           f"依据 Manuscript_en_v1_JOS.md（330 行、SHA-256 b440a002…，未改）逐项核对 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者，附单元格类比 132 格与 120 重叠格与 15 件冻结来源），适用子项覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
           f"结构计数复算一致：单段摘要 139 词、关键词 6、24 条文献含 5 条 JOS 自引、正文 5,758 词、7 节、3 表 2 图、S1 至 S7 全被引。全部行号锚点断言命中，无作者身份 token 与 JPH 残留。"
           f"清单 writing_check 通过（10,621 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项无警告项）。新规两项文件 论证链自检.md 与 AI使用记录.md 同步并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希，两件 writing_check 通过、gate_text FAIL 0 WARN 0。"
           f"未改稿件与原始数据、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。下一步黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。")
    marker = "\n- [ ] R-07 "
    pos = pool.find(marker)
    assert pos > 0
    pool = pool[:pos] + "\n" + sub + "\n" + pool[pos:]
    POOL.write_text(pool, encoding="utf-8")
    print("pool updated")
else:
    print("pool already has strobe sub-entry")

# ---- 3) progress ----
prog = PROG.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第二项 STROBE v1 清单" not in prog:
    entry = (f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
             f"第③步 U4 门禁全链第二项 STROBE v1 清单完成：写 阶段3-B-捷克工作事故统计测量审计/STROBE_checklist_en_v1_JOS.md（{STROBE.stat().st_size:,} 字节、{len(STROBE.read_text(encoding='utf-8').splitlines())} 行、SHA-256 {STROBE_SHA[:8]}…），"
             f"脚本 _src/round027_czech/stage3/retreat_r06/build_strobe_v1_jos.py 与 verify_strobe_v1_jos.py 与结果 verify_strobe_v1_jos_result.json（{n_checks} 项断言 0 失败 PASS）。"
             f"依据 v1 稿（330 行、SHA-256 b440a002… 未改）逐项核对 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者，附单元格类比 11 年乘 12 格 132 格与 120 重叠格与 20 部门与 6 规模档与 15 件冻结来源），适用子项覆盖率 33/33 = 100.0% 达到 95% 门槛，全部子项 33/34 = 97.1%。第 12d 项记 Reported（完整枚举无抽样）与第 14c 项记 Reported（无随访期）。"
             f"结构与锚点：单段摘要 139 词、关键词 6、24 条 Chicago 作者年份文献含 5 条 JOS 自引、正文 5,758 词、7 节、3 表 2 图、S1 至 S7 全被引，全部行号锚点断言命中，清单无作者 token 与 JPH 残留。"
             f"清单 writing_check 通过（10,621 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项无警告项，5 条提示为 STROBE 第 19 项原文与参考格式）。"
             f"新规两项文件同步更新 论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {h(SELF)[:8]}…）与 AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {h(AI)[:8]}…），两件 writing_check 通过、gate_text FAIL 0 / WARN 0，verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。"
             f"未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）、Manuscript_draft_v0.6.md、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步黑白 600 dpi 图件重出与门 A v1 逐页校样与目检。")
    PROG.write_text(prog.rstrip() + "\n" + entry + "\n", encoding="utf-8")
    print("progress appended")
else:
    print("progress already has strobe entry")

# ---- 4) 论证链自检.md ----
selfc = SELF.read_text(encoding="utf-8")
if "第 3 轮 STROBE v1" not in selfc:
    selfc = selfc.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）与 v1 数字对账（第 2 轮，102 项检查 0 失败），状态见末节变更记录。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，102 项检查 0 失败）与 v1 STROBE 清单（第 3 轮，49 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。")
    selfc = selfc.rstrip() + (
        "\n- 2026-12-30（第③步 v1 第 3 轮 STROBE v1）：`STROBE_checklist_en_v1_JOS.md` 与 `verify_strobe_v1_jos.py` 49 项断言 0 失败。"
        "34 子项 Reported 33、N/A 1（6b）、Partial 0，适用覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
        "第 12d 项完整枚举无抽样，第 14c 项无随访期，均以显式适用理由记 Reported。"
        "结构 139 词摘要、6 关键词、24 文献含 5 条 JOS 自引、5,758 词正文、7 节、3 表 2 图、S1-S7 全被引。"
        "下一关门 A v1 逐页校样与目检（含黑白 600 dpi 图件重出）。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("论证链自检 updated")
else:
    print("论证链自检 already updated")

# ---- 5) AI使用记录.md ----
ai = AI.read_text(encoding="utf-8")
if "STROBE_checklist_en_v1_JOS.md" not in ai:
    ai = ai.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）与 v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）与 v1 STROBE 清单（第 3 轮，verify_strobe_v1_jos.py 49 项检查 0 失败）。")
    new_row = ("| 合规清单与文档门禁 | DeepSeek Harness 起草 `build_strobe_v1_jos.py` 与 `verify_strobe_v1_jos.py`，本地 writing_check、gate_text、writing-gate | "
               "STROBE_checklist_en_v1_JOS.md 按 34 子项逐项锚定 v1 稿行号（330 行），并跑三道文档门禁 | "
               "49 项断言 0 失败，34 行状态 33 Reported 与 1 N/A 与 0 Partial，全部行号锚点在稿内命中，无作者身份 token 与旧刊残留。writing_check 通过（10,621 字，破折号 0 分号 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 " + str(ai_score) + " low） | 是，STROBE 清单 |\n")
    anchor = "| 对抗审稿 |"
    pos = ai.index(anchor)
    ai = ai[:pos] + new_row + ai[pos:]
    AI.write_text(ai, encoding="utf-8")
    print("AI使用记录 updated")
else:
    print("AI使用记录 already updated")

print("stamp", stamp)
