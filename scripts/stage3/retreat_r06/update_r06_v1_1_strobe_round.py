# -*- coding: utf-8 -*-
"""Append the R-06 step 3 U4 STROBE v1.1 checklist round to record, pool and progress."""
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
MS = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
STROBE = S3 / "STROBE_checklist_en_v1.1_JOS.md"
RESJSON = R06 / "verify_strobe_v1_1_jos_result.json"
GATES = R06 / "stage3_v1_1_jos_strobe_doc_gates.json"
CGATES = R06 / "stage3_v1_1_jos_strobe_companions_doc_gates.json"
V11_RES = R06 / "verify_en_v1_1_jos_result.json"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert STROBE.exists() and RESJSON.exists() and GATES.exists() and CGATES.exists() and V11_RES.exists()
res = json.loads(RESJSON.read_text(encoding="utf-8"))
n_checks = res["checks_total"]
n_fail = res["checks_failed"]
assert n_fail == 0 and res["all_pass"] and n_checks == 76, (n_checks, n_fail)
gates = json.loads(GATES.read_text(encoding="utf-8"))
assert gates["all_pass"], gates
g = gates["documents"]["strobe_checklist_v1_1_jos"]
assert g["writing_check_rc"] == 0 and g["gate_text_rc"] == 0 and g["writing_gate_rc"] == 0
assert h(MS) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
make_sha = h(STROBE)
strobe_bytes = STROBE.stat().st_size
strobe_lines = len(STROBE.read_text(encoding="utf-8").splitlines())
wc_out = g["writing_check_out"]
wc_chars = None
for line in wc_out.splitlines():
    if line.startswith("字数"):
        wc_chars = int(line.split(":", 1)[1].strip().replace(",", ""))
assert wc_chars == 11306, wc_chars
gt = g["gate_text"]
wg = g["writing_gate"]
assert gt["fail"] == 0 and gt["warn"] == 0, gt
assert wg["level"] == "PASS" and not wg["blocking"], wg
ai_score = (wg.get("ai") or {}).get("ai_score")
assert ai_score == 54.8, ai_score

cg = json.loads(CGATES.read_text(encoding="utf-8"))
assert cg["all_pass"], cg
cs = cg["documents"]["self_check"]
ca = cg["documents"]["ai_record"]
assert cs["writing_check_rc"] == 0 and cs["gate_text_rc"] == 0
assert ca["writing_check_rc"] == 0 and ca["gate_text_rc"] == 0
assert cs["gate_text"]["fail"] == 0 and cs["gate_text"]["warn"] == 0
assert ca["gate_text"]["fail"] == 0 and ca["gate_text"]["warn"] == 0
v11 = json.loads(V11_RES.read_text(encoding="utf-8"))
assert v11["n_checks"] == 481 and v11["n_failed"] == 0, (v11["n_checks"], v11["n_failed"])
assert v11["meta"]["companions"]["self_check"]["sha256"] == h(SELF)
assert v11["meta"]["companions"]["ai_record"]["sha256"] == h(AI)
self_bytes = SELF.stat().st_size
self_sha = h(SELF)
ai_bytes = AI.stat().st_size
ai_sha = h(AI)

# ---- 1) record ----
rec = REC.read_text(encoding="utf-8")
if "## 十二、第③步 U4 门禁全链第七项 STROBE v1.1 清单" not in rec:
    section = f"""

## 十二、第③步 U4 门禁全链第七项 STROBE v1.1 清单（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 清单对象：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（57,837 字节、330 行、SHA-256 `1749dcaa…`，未改）。写 `STROBE_checklist_en_v1.1_JOS.md`（{strobe_bytes:,} 字节、{strobe_lines} 行、SHA-256 `{make_sha[:8]}`…），构建脚本 `_src/round027_czech/stage3/retreat_r06/build_strobe_v1_1_jos.py` 与独立核验脚本 `verify_strobe_v1_1_jos.py`（{n_checks} 项断言 0 失败，结果 `verify_strobe_v1_1_jos_result.json`）。
- 覆盖：逐项核对 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、Not applicable 1（第 6b 项，无匹配设计与无个体参与者，附单元格层面类比为 11 年乘 12 格共 132 格、120 重叠格、20 个 NACE 部门、6 个规模档与 15 件冻结来源）。适用子项覆盖率 33/33 = 100.0% 达到 95% 门槛，全部子项 33/34 = 97.1%。第 12d 项以完整枚举无抽样策略记 Reported，第 14c 项以无随访期记 Reported。
- v1.1 更新：全部行号与内容按 v1.1 重锚，单段摘要 138 词、关键词 6、正文 5,907 词（Introduction 790、Data and definitions 435、Audit framework and methods 1,148、Results 2,214、Discussion 1,126、Conclusions 194）、7 节、24 条 Chicago 作者年份文献（含 5 条 JOS 本刊自引）、3 表 2 图、Supplementary Tables S1-S7 全部被引，References 起于 L282、Figure legends L270-L276。纠正源文件构成计数为 13 件官方文件（10 件国家文件加 3 件 Eurostat ESAW 提取）加 2 套 Eurostat 基准提取共 15 件冻结来源。全部行号锚点逐条断言命中，引用行号均在 1 至 330 范围内，清单无作者身份 token 与旧刊 JPH 残留。
- 文档门禁：STROBE 清单 writing_check 通过（{wc_chars:,} 字，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0（结论可交付），writing-gate PASS（AI 率 {ai_score} low，无阻断项无警告项，5 条 advisory 为 Limitation 词与参考与注释超长句），日志存 `_src/round027_czech/stage3/retreat_r06/stage3_v1_1_jos_strobe_doc_gates.json`。
- 新规两项文件同步：`论证链自检.md` 追加第 8 轮 STROBE v1.1 状态（{self_bytes:,} 字节、SHA-256 `{self_sha[:8]}`…），`AI使用记录.md` 补记清单与校验脚本（{ai_bytes:,} 字节、SHA-256 `{ai_sha[:8]}`…）。两件 writing_check 通过（{cs['writing_check_chars']:,} 字与 {ca['writing_check_chars']:,} 字），gate_text FAIL 0 与 WARN 0。并重跑 verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。
- 未改 `Manuscript_en_v1.1_JOS.md`（SHA-256 1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、STROBE v1、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：门 A v1.1 逐页校样与目检、门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商）。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")
    print("record appended")
else:
    print("record already has v1.1 strobe section")

# ---- 2) pool ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    f"第③步 U4 门禁全链第七项 STROBE v1.1 清单完成（Journal of Official Statistics 标准）："
    f"写 阶段3-B-捷克工作事故统计测量审计/STROBE_checklist_en_v1.1_JOS.md（{strobe_bytes:,} 字节、{strobe_lines} 行、SHA-256 {make_sha[:8]}…），"
    f"构建脚本 _src/round027_czech/stage3/retreat_r06/build_strobe_v1_1_jos.py 与独立核验脚本 verify_strobe_v1_1_jos.py（{n_checks} 项断言 0 失败 PASS，结果 verify_strobe_v1_1_jos_result.json）。"
    "依据 Manuscript_en_v1.1_JOS.md（330 行、SHA-256 1749dcaa…，未改）逐项重锚 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者，附单元格类比 132 格与 120 重叠格与 15 件冻结来源），"
    "适用子项覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
    "v1.1 更新：摘要 138 词、关键词 6、正文 5,907 词（790/435/1,148/2,214/1,126/194）、7 节、24 条文献含 5 条 JOS 自引、3 表 2 图、S1 至 S7 全被引，References 起于 L282、Figure legends L270-L276；"
    "源文件构成计数更正为 13 件官方文件（10 件国家文件加 3 件 Eurostat ESAW 提取）加 2 套 Eurostat 基准提取共 15 件冻结来源。全部行号锚点断言命中，无作者身份 token 与 JPH 残留。"
    f"清单 writing_check 通过（{wc_chars:,} 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项无警告项，5 条 advisory）。"
    f"新规两项文件同步更新 论证链自检.md（{self_bytes:,} 字节、SHA-256 {self_sha[:8]}…）与 AI使用记录.md（{ai_bytes:,} 字节、SHA-256 {ai_sha[:8]}…），两件 writing_check 通过、gate_text FAIL 0 / WARN 0，verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。"
    "未改 Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）、Manuscript_en_v1_JOS.md（b440a002… 未变）、Manuscript_draft_v0.6.md、STROBE v1、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-06 保持未完成。下一步门 A v1.1 逐页校样与目检、门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商）。"
)
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第七项 STROBE v1.1 清单" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "  - 2026-12-30 23:27 新版手册已读（2026-12-30），已完成完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。第③步 U4 门禁全链第六项 v1.1 数字对账完成"
    pos = pool.find(anchor)
    assert pos >= 0, "anchor not found"
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.1 strobe sub-entry")

# ---- 3) progress ----
prog = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第七项 STROBE v1.1 清单完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.1 strobe entry")

print("stamp", stamp)
print("strobe", strobe_bytes, make_sha)
print("self", self_bytes, self_sha)
print("ai", ai_bytes, ai_sha)
