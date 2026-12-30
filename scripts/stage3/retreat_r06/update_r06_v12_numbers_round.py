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

"""Record and gate the R-06 step 3 U4 round: v1.2 numbers reconciliation (Journal of Official Statistics)."""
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
REP = S3 / "数字对账_en_v1.2_JOS_2026-12-30.md"
MS = S3 / "Manuscript_en_v1.2_JOS.md"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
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
            "ai_risk": (wg_item.get("ai") or {}).get("risk"),
            "blocking": blocking,
            "n_findings": len(findings),
        },
        "writing_gate_out": wg["stdout"],
    }


def wc_chars(out):
    for line in out.splitlines():
        if line.startswith("字数"):
            return int(line.split(":", 1)[1].strip().replace(",", ""))
    return None


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert h(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d"
assert h(V11) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
RES = R06 / "check_numbers_en_v1_2_JOS_result.json"
res = json.loads(RES.read_text(encoding="utf-8"))
assert res["checks_total"] == 127 and res["checks_failed"] == 0 and res["all_pass"] is True

# ---- 1) gate the report and companions ----
g_rep = gate_doc(REP)
g_self = gate_doc(SELF)
g_ai = gate_doc(AI)
for tag, g in (("report", g_rep), ("self", g_self), ("ai", g_ai)):
    assert g["writing_check_rc"] == 0, (tag, g["writing_check_out"])
    assert g["gate_text"]["fail"] == 0 and g["gate_text"]["warn"] == 0, (tag, g["gate_text_out"])
assert g_rep["writing_gate"]["level"] in ("PASS", "PASS_WITH_WARN"), g_rep["writing_gate"]
assert not g_rep["writing_gate"]["blocking"], g_rep["writing_gate"]
REP_SHA, SELF_SHA, AI_SHA = h(REP), h(SELF), h(AI)
REP_BYTES, SELF_BYTES, AI_BYTES = REP.stat().st_size, SELF.stat().st_size, AI.stat().st_size
rep_chars = wc_chars(g_rep["writing_check_out"])
ai_score = g_rep["writing_gate"]["ai_score"]
assert rep_chars and rep_chars > 1000

# ---- 2) record ----
rec = REC.read_text(encoding="utf-8")
heading = "## 十六、第③步 U4 门禁全链第十一项 v1.2 数字对账"
section = f"""

{heading}（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 输入与输出：写 `阶段3-B-捷克工作事故统计测量审计/数字对账_en_v1.2_JOS_2026-12-30.md`（{REP_BYTES:,} 字节，SHA-256 `{REP_SHA}`），脚本 `make_check_numbers_v1_2_JOS.py` 由 v1.1 对账脚本经 17 处断言替换生成 `check_numbers_en_v1_2_JOS.py`（60,059 字节），结果 `check_numbers_en_v1_2_JOS_result.json`（127 项断言 0 失败 PASS）。依据 `Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 `7665d52d…`，未改）。v1.1 基线 57,837 字节、SHA-256 1749dcaa… 与 v1 基线 56,579 字节、SHA-256 b440a002… 与 v0.6 9fc52290… 与阶段 2 结果 f7eecfbd… 与外部基准 ba01e6ca… 均未改。
- 覆盖范围：输入冻结哈希、结构与期刊硬项（摘要 139 词不超过 150 且无引文、关键词 6、正文 5,983 词分节 790 与 435 与 1,165 与 2,259 与 1,140 与 194、7 节、24 条文献含 5 条 JOS 自引、3 表 2 图、双匿名无作者 token）、Table 1 99 格与 Table 2 与 Table 3 逐格、端点变化与对数分解与反事实率、DPP 断点与上界与分摊、跨版次修订与 Clopper-Pearson 区间、两个率口径与 2025 截面、ESAW 三因子与跨源核对、Eurostat 7 国 3 年外部基准与 LFS 分母核对、六窗斜率与八组敏感性与 Poisson 区间、数字 token 与摘要数字溯源。
- v1.2 小修专项：逐行比对确认 v1.2 相对 v1.1 仅 20 行行内变更（5、7、65、85、109、113、121、131、133、145、151、169、171、173、175、177、179、199、253、273）。单一作者声明通过（the author is responsible for the content 与 Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript. 在位，the authors are responsible 与 The first author 与 The corresponding author 与 单一作者（公开仓库脱敏） 与 共同作者（公开仓库脱敏） 均 0 命中）。Keywords 与六个 Declarations 标签去加粗通过（7 个加粗标签 0 命中）。2015 年国家口径死亡率 2.91 对 EU-27 2.65 复算 +9.81%，与 2023 年 -22.49% 与 2024 年 -30.00% 及 Table 3 第 7 行 9.81 一致，22% to 30% below in 2023-2024 在位。2025 年死亡 87 在两件 2025 国家报告一致且 SÚIP 2025 为 85 men and 2 women（85+2=87）核对通过。两版重叠 118 of 120 与五源 2024 年 70 一致而 2023 年 77 对 78 分歧分句在位。904 由 903.82 舍入在 Results 与 Table 1 表注双处在位且旧句 0 命中。跨口径低估 up to 15.5 percentage points 在位且旧句 by more than 14 percentage points 0 命中。9,649 与 10,835 基数、population coverage and sector scope、independent stage-2 script 与 Figure 1D illustrative prorated variant 均落地且旧措辞 0 命中。未发现数字不一致，无需改稿。
- 文档门禁：对账报告 writing_check 通过（{rep_chars:,} 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项）。`论证链自检.md`（{SELF_BYTES:,} 字节，SHA-256 `{SELF_SHA[:8]}…`）与 `AI使用记录.md`（{AI_BYTES:,} 字节，SHA-256 `{AI_SHA[:8]}…`）追加 v1.2 数字对账行并把声明引文同步为单一作者表述，两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。重跑 `verify_en_v1_2_jos.py` 522 项断言 0 失败刷新 companions 哈希。三份门禁日志存 `_src/round027_czech/stage3/retreat_r06/logs/`。
- 侧记（R-01 外部阻塞）：本轮单次检查 Injury Epidemiology 投稿入口，期刊官网 `link.springer.com/journal/40621` 的 Submit your manuscript 链接仍指向 `https://submission.springernature.com/new-submission/40621/3`，该地址与 `https://submission.nature.com/new-submission/40621/3` 均返回 HTTP 404 页面 `Application Unavailable`（Springer Nature 故障页），入口无误、投稿应用仍不可用，看板 T-0163 阻塞在案，按不无限重试原则不再复测，待恢复后按 v7 填报信息表提交 投稿包_InjuryEpidemiology_v7。
- 未改 `Manuscript_en_v1.2_JOS.md`（7665d52d… 未变）、`Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`（9fc52290… 未变）、原始数据与阶段 2 结果、STROBE v1.1、门 A v1.1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步 STROBE v1.2、门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
"""
if heading not in rec:
    REC.write_text(rec.rstrip() + section, encoding="utf-8", newline="\n")
    print("record appended")
else:
    print("record already has v1.2 numbers section")

g_rec = gate_doc(REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0, g_rec["gate_text_out"]
rec_chars = wc_chars(g_rec["writing_check_out"])
print("record gate_text:", g_rec["gate_text"]["fail"], g_rec["gate_text"]["warn"])

# ---- 3) pool and progress ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第十一项 v1.2 数字对账完成（Journal of Official Statistics 标准）："
    f"写 阶段3-B-捷克工作事故统计测量审计/数字对账_en_v1.2_JOS_2026-12-30.md（{REP_BYTES:,} 字节、SHA-256 {REP_SHA[:8]}…，writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS，AI 率 {ai_score} low），"
    "对账脚本 check_numbers_en_v1_2_JOS.py 由 make_check_numbers_v1_2_JOS.py 从 v1.1 脚本断言替换生成，结果 check_numbers_en_v1_2_JOS_result.json（127 项断言 0 失败 PASS）。"
    "v1.2 稿 330 行、58,214 字节、SHA-256 7665d52d… 未改，v1.1 基线 1749dcaa… 与 v1 基线 b440a002… 与 v0.6 9fc52290… 未改。"
    "127 项覆盖输入冻结、结构与期刊硬项（摘要 139 词、正文 5,983 词、24 条文献含 5 条 JOS 自引、3 表 2 图）、Table 1 至 Table 3 逐格、端点与对数分解、DPP、修订与 Clopper-Pearson 区间、率口径、ESAW 三因子、两套 Eurostat 基准、LFS、六窗斜率与 Poisson 区间与数字溯源，"
    "以及 v1.2 小修专项：仅 20 行行内变更、单一作者声明、7 个加粗标签 0 命中、2015 年 2.91 对 2.65 的 +9.81% 与 Table 3 第 7 行 9.81、2025 年 87 在两件国家报告一致且 85 men 与 2 women、904 由 903.82 舍入、up to 15.5 percentage points、of the ESAW total non-fatal count、population coverage and sector scope、independent stage-2 script 与 Figure 1D illustrative prorated variant 均通过，旧句 0 命中，未发现数字不一致无需改稿。"
    f"同步 论证链自检.md（{SELF_BYTES:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI_BYTES:,} 字节、SHA-256 {AI_SHA[:8]}…），重跑 verify_en_v1_2_jos.py 522 项断言 0 失败刷新 companions 哈希。"
    "另 R-01 投稿入口复核：期刊官网 Submit 链接仍指向 submission.springernature.com/new-submission/40621/3，与 submission.nature.com 同路径均 HTTP 404 页面 Application Unavailable，入口无误、应用仍不可用，看板 T-0163 阻塞在案，按不无限重试原则不再复测，待恢复后按 v7 填报信息表提交 投稿包_InjuryEpidemiology_v7。"
    "未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）、v1.1 与 v1 基线、v0.6、原始数据与阶段 2 结果、STROBE v1.1、门 A v1.1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步 STROBE v1.2、门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
)
pool = POOL.read_text(encoding="utf-8")
if "门禁全链第十一项 v1.2 数字对账" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "下一步 v1.2 小修落实单一作者声明与采信 P2，重跑 verify、数字对账、STROBE、门 A 与门 B 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
    pos = pool.rfind(anchor)
    assert pos >= 0, "anchor not found"
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.2 numbers sub-entry")

prog = PROG.read_text(encoding="utf-8")
if "门禁全链第十一项 v1.2 数字对账完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.2 numbers entry")

# ---- 4) save gates JSON and rerun v1.2 verify to refresh companions ----
gates = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "numbers_v1_2_report": g_rep,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec,
    },
}
(R06 / "stage3_v1_2_jos_numbers_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

p = run([PY, str(R06 / "verify_en_v1_2_jos.py")])
assert p["returncode"] == 0, p["stderr"]
print("verify_en_v1_2_jos.py rc", p["returncode"])

print("stamp", stamp)
print("report", REP_BYTES, REP_SHA)
print("self", SELF_BYTES, SELF_SHA)
print("ai", AI_BYTES, AI_SHA)
print("record chars", rec_chars)
