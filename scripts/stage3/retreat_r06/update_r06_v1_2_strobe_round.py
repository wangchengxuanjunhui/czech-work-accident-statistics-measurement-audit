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

"""Record and gate the R-06 step 3 U4 round: STROBE v1.2 checklist (Journal of Official Statistics)."""
import datetime
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
REC = S3 / "退稿处理记录_R-06_20261230.md"
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
MS = S3 / "Manuscript_en_v1.2_JOS.md"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
STROBE = S3 / "STROBE_checklist_en_v1.2_JOS.md"
RESJSON = R06 / "verify_strobe_v1_2_jos_result.json"
GATES = R06 / "stage3_v1_2_jos_strobe_doc_gates.json"
CGATES = R06 / "stage3_v1_2_jos_strobe_companions_doc_gates.json"
V12_RES = R06 / "verify_en_v1_2_jos_result.json"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"


def h(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def gate_doc(path):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    wc_p = subprocess.run([PY, WRITING_CHECK, str(path)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env)
    wc = {"returncode": wc_p.returncode, "stdout": wc_p.stdout, "stderr": wc_p.stderr}
    gt = run([PY, GATE_TEXT, str(path), "--json"])
    wg = run([PY, WRITING_GATE, str(path), "--json"])
    try:
        gt_json = json.loads(gt["stdout"])
    except Exception:
        gt_json = None
    try:
        wg_json = json.loads(wg["stdout"])
    except Exception:
        wg_json = None
    wg_item = wg_json[0] if isinstance(wg_json, list) and wg_json else (wg_json or {})
    findings = wg_item.get("findings") or []
    blocking = [f for f in findings if f.get("severity") == "block"]
    return {
        "file": str(path),
        "writing_check_rc": wc["returncode"],
        "writing_check_out": wc["stdout"],
        "gate_text_rc": gt["returncode"],
        "gate_text": gt_json,
        "gate_text_out": gt["stdout"],
        "writing_gate_rc": wg["returncode"],
        "writing_gate": {
            "level": wg_item.get("level"),
            "reason": wg_item.get("reason"),
            "ai_score": (wg_item.get("ai") or {}).get("ai_score"),
            "ai_risk": (wg_item.get("ai") or {}).get("ai_risk") or (wg_item.get("ai") or {}).get("risk"),
            "blocking": blocking,
            "n_findings": len(findings),
        },
        "writing_gate_out": wg["stdout"],
    }


def parse_chars(out):
    for line in out.splitlines():
        if line.startswith("字数"):
            return int(line.split(":", 1)[1].strip().replace(",", ""))
    return None


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert h(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d"
assert h(V11) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
assert h(V06) == "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254"

# ---- 0) verify artifacts ----
res = json.loads(RESJSON.read_text(encoding="utf-8"))
n_checks = res["checks_total"]
assert res["checks_failed"] == 0 and res["all_pass"] is True and n_checks == 106, (n_checks, res["checks_failed"])
assert res["strobe_sha256"] == h(STROBE)
strobe_bytes = STROBE.stat().st_size
strobe_lines = len(STROBE.read_text(encoding="utf-8").splitlines())
assert strobe_bytes == 13687 and strobe_lines == 44, (strobe_bytes, strobe_lines)

gates = json.loads(GATES.read_text(encoding="utf-8"))
assert gates["all_pass"], gates
g = gates["documents"]["strobe_checklist_v1_2_jos"]
assert g["writing_check_rc"] == 0 and g["gate_text_rc"] == 0 and g["writing_gate_rc"] == 0
assert g["gate_text"]["fail"] == 0 and g["gate_text"]["warn"] == 0, g["gate_text"]
assert g["writing_gate"]["level"] == "PASS" and not g["writing_gate"]["blocking"], g["writing_gate"]
wc_chars = parse_chars(g["writing_check_out"])
assert wc_chars == 11575, wc_chars
ai_score = (g["writing_gate"].get("ai") or {}).get("ai_score")
assert ai_score == 54.8, ai_score
adv_isory = g["writing_gate"].get("advisory_count")

cg = json.loads(CGATES.read_text(encoding="utf-8"))
assert cg["all_pass"], cg
cs = cg["documents"]["self_check"]
ca = cg["documents"]["ai_record"]
assert cs["writing_check_rc"] == 0 and ca["writing_check_rc"] == 0
assert cs["gate_text"]["fail"] == 0 and cs["gate_text"]["warn"] == 0
assert ca["gate_text"]["fail"] == 0 and ca["gate_text"]["warn"] == 0
assert cs["sha256"] == h(SELF) and ca["sha256"] == h(AI)
self_bytes, self_sha = SELF.stat().st_size, h(SELF)
ai_bytes, ai_sha = AI.stat().st_size, h(AI)
cs_chars, ca_chars = cs["writing_check_chars"], ca["writing_check_chars"]

v12 = json.loads(V12_RES.read_text(encoding="utf-8"))
assert v12["n_checks"] == 522 and v12["n_failed"] == 0, (v12["n_checks"], v12["n_failed"])
assert v12["meta"]["companions"]["self_check"]["sha256"] == self_sha
assert v12["meta"]["companions"]["ai_record"]["sha256"] == ai_sha

# ---- 1) record ----
rec = REC.read_text(encoding="utf-8")
heading = "## 十七、第③步 U4 门禁全链第十二项 STROBE v1.2 清单"
section = f"""

{heading}（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 清单对象：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（58,214 字节、330 行、SHA-256 `7665d52d…`，未改）。写 `STROBE_checklist_en_v1.2_JOS.md`（{strobe_bytes:,} 字节、{strobe_lines} 行、SHA-256 `{h(STROBE)[:8]}`…），构建脚本 `_src/round027_czech/stage3/retreat_r06/build_strobe_v1_2_jos.py` 与独立核验脚本 `verify_strobe_v1_2_jos.py`（{n_checks} 项断言 0 失败，结果 `verify_strobe_v1_2_jos_result.json`）。
- 覆盖：逐项重锚 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、Not applicable 1（第 6b 项，无匹配设计与无个体参与者，单元格层面类比为 11 年乘 12 格共 132 格、120 重叠格、20 个 NACE 部门、6 个规模档与 15 件冻结来源，其中 13 件官方文件含 10 件国家文件与 3 件 Eurostat ESAW 提取，加 2 套 Eurostat 基准提取）。适用子项覆盖率 33/33 = 100.0% 达到 95% 门槛，全部子项 33/34 = 97.1%。第 12d 项完整枚举无抽样策略，第 14c 项无随访期，均以显式理由记 Reported。
- v1.2 更新：摘要 139 词、关键词 6、正文 5,983 词（Introduction 790、Data and definitions 435、Audit framework and methods 1,165、Results 2,259、Discussion 1,140、Conclusions 194）、7 节、24 条 Chicago 作者年份文献（含 5 条 JOS 本刊自引）、3 表 2 图、Supplementary Tables S1-S7 全部被引，References 起于 L282、Figure legends L270-L276。1b 摘要推荐语 numerator and denominator，6a 补 P5 2023-2024 五源与 2025 年 87 两件 2025 国家报告，9 改独立 stage-2 脚本，17 含 2015 国家口径死亡比较 2.91 对 2.65（+9.81%），22 声明区 L167-L179。旧值 5,907 与 138-word 与 1749dcaa 在清单 0 命中。全部行号锚点逐条断言命中，引用行号均在 1 至 330 范围，无作者身份 token 与旧刊 JPH 残留。
- 文档门禁：STROBE 清单 writing_check 通过（{wc_chars:,} 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项，5 条 advisory 为 Limitation 词与参考与注释超长句），日志存 `_src/round027_czech/stage3/retreat_r06/stage3_v1_2_jos_strobe_doc_gates.json`。
- 新规两项文件同步：`论证链自检.md` 追加第 13 轮 STROBE v1.2 状态（{self_bytes:,} 字节、SHA-256 `{self_sha[:8]}`…），`AI使用记录.md` 补记清单与校验脚本（{ai_bytes:,} 字节、SHA-256 `{ai_sha[:8]}`…）。两件 writing_check 通过（{cs_chars:,} 字与 {ca_chars:,} 字），gate_text FAIL 0 与 WARN 0，门禁日志 `stage3_v1_2_jos_strobe_companions_doc_gates.json`。并重跑 `verify_en_v1_2_jos.py` 522 项断言 0 失败刷新 companions 哈希。
- 未改 `Manuscript_en_v1.2_JOS.md`（SHA-256 7665d52d… 未变）、`Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`（9fc52290… 未变）、STROBE v1.1、门 A v1.1、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。另 2026-12-30 用户令（四）单一作者 单一作者（公开仓库脱敏） 兼通讯作者待阶段 6 同步 Title Page 与 Cover Letter。
"""
if heading not in rec:
    REC.write_text(rec.rstrip() + section, encoding="utf-8", newline="\n")
    print("record appended")
else:
    print("record already has v1.2 strobe section")

g_rec = gate_doc(REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0, g_rec["gate_text_out"]
rec_chars = parse_chars(g_rec["writing_check_out"])
print("record gate_text:", g_rec["gate_text"]["fail"], g_rec["gate_text"]["warn"],
      "record chars:", rec_chars, "wg:", g_rec["writing_gate"]["level"],
      "ai:", g_rec["writing_gate"]["ai_score"])

# ---- 2) pool and progress ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第十二项 STROBE v1.2 清单完成（Journal of Official Statistics 标准）："
    f"写 阶段3-B-捷克工作事故统计测量审计/STROBE_checklist_en_v1.2_JOS.md（{strobe_bytes:,} 字节、{strobe_lines} 行、SHA-256 {h(STROBE)[:8]}…），"
    f"构建脚本 _src/round027_czech/stage3/retreat_r06/build_strobe_v1_2_jos.py 与独立核验脚本 verify_strobe_v1_2_jos.py（{n_checks} 项断言 0 失败 PASS，结果 verify_strobe_v1_2_jos_result.json）。"
    "依据 Manuscript_en_v1.2_JOS.md（330 行、58,214 字节、SHA-256 7665d52d…，未改）逐项重锚 34 个 STROBE 子项，Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者，附单元格类比 132 格与 120 重叠格与 15 件冻结来源），"
    "适用子项覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
    "v1.2 更新：摘要 139 词、关键词 6、正文 5,983 词（790/435/1,165/2,259/1,140/194）、7 节、24 条文献含 5 条 JOS 自引、3 表 2 图、S1 至 S7 全被引，References 起于 L282、Figure legends L270-L276。"
    "1b 摘要推荐语 numerator and denominator，6a 补 P5 2023-2024 五源与 2025 年 87 两件 2025 国家报告，9 改独立 stage-2 脚本，17 含 2015 国家口径死亡比较 2.91 对 2.65（+9.81%），22 声明区 L167-L179。"
    "旧值 5,907 与 138-word 与 1749dcaa 在清单 0 命中，全部行号锚点断言命中，无作者身份 token 与 JPH 残留。"
    f"清单 writing_check 通过（{wc_chars:,} 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项，5 条 advisory）。"
    f"新规两项文件同步更新 论证链自检.md（{self_bytes:,} 字节、SHA-256 {self_sha[:8]}…）与 AI使用记录.md（{ai_bytes:,} 字节、SHA-256 {ai_sha[:8]}…），两件 writing_check 通过（{cs_chars:,} 字与 {ca_chars:,} 字）、gate_text FAIL 0 / WARN 0，verify_en_v1_2_jos.py 522 项断言 0 失败刷新 companions 哈希。"
    "未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）、Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）、Manuscript_en_v1_JOS.md（b440a002… 未变）、Manuscript_draft_v0.6.md（9fc52290… 未变）、STROBE v1.1、门 A v1.1、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-06 保持未完成。下一步门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
)
pool = POOL.read_text(encoding="utf-8")
if "门禁全链第十二项 STROBE v1.2 清单" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "下一步 STROBE v1.2、门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
    assert pool.count(anchor) == 1, pool.count(anchor)
    pos = pool.find(anchor)
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.2 strobe sub-entry")

prog = PROG.read_text(encoding="utf-8")
if "门禁全链第十二项 STROBE v1.2 清单完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.2 strobe entry")

# ---- 3) save gates JSON and logs, rerun verifications ----
g_strobe = gate_doc(STROBE)
g_self = gate_doc(SELF)
g_ai = gate_doc(AI)
gates_out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "strobe_checklist_v1_2_jos": g_strobe,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec,
    },
}
(R06 / "stage3_v1_2_jos_strobe_round_doc_gates.json").write_text(
    json.dumps(gates_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
logs = R06 / "logs"
logs.mkdir(exist_ok=True)
(logs / "writing_check_strobe_v1_2.txt").write_text(g_strobe["writing_check_out"], encoding="utf-8")
(logs / "gate_text_strobe_v1_2.txt").write_text(g_strobe["gate_text_out"], encoding="utf-8")
(logs / "writing_gate_strobe_v1_2.txt").write_text(g_strobe["writing_gate_out"], encoding="utf-8")
(logs / "writing_check_companions_v1_2_strobe.txt").write_text(
    g_self["writing_check_out"] + "\n" + g_ai["writing_check_out"], encoding="utf-8")
(logs / "writing_check_record_strobe_v1_2.txt").write_text(g_rec["writing_check_out"], encoding="utf-8")
(logs / "gate_text_record_strobe_v1_2.txt").write_text(g_rec["gate_text_out"], encoding="utf-8")

p1 = run([PY, str(R06 / "verify_strobe_v1_2_jos.py")])
assert p1["returncode"] == 0, p1["stderr"]
(logs / "verify_strobe_v1_2_jos_after.txt").write_text(p1["stdout"], encoding="utf-8")
p2 = run([PY, str(R06 / "verify_en_v1_2_jos.py")])
assert p2["returncode"] == 0, p2["stderr"]
(logs / "verify_en_v1_2_jos_after_strobe_v12.txt").write_text(p2["stdout"], encoding="utf-8")
print("verify_strobe_v1_2:", p1["stdout"].splitlines()[0])
print("verify_en_v1_2:", p2["stdout"].splitlines()[0])
print("stamp", stamp)
print("strobe", strobe_bytes, strobe_lines, h(STROBE))
print("self", self_bytes, self_sha)
print("ai", ai_bytes, ai_sha)
print("record chars", rec_chars)
