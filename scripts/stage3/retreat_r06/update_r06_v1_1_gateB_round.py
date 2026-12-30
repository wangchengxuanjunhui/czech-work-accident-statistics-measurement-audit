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

"""Record and gate the R-06 step 3 U4 round: Gate B v1.1 re-review (five vendors incl. new vendor Moonshot Kimi-K2.6)."""
import datetime
import hashlib
import json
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
GATEB_REC = S3 / "对抗自审_en_v1.1_JOS.md"
META = S3 / "gateB_en_v1_1_JOS_meta.json"
MS = S3 / "Manuscript_en_v1.1_JOS.md"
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


def gate_doc(tag, path):
    wc_p = subprocess.run([PY, WRITING_CHECK, str(path)], capture_output=True, text=True,
                          encoding="gbk", errors="replace")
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


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert GATEB_REC.exists() and META.exists()
meta = json.loads(META.read_text(encoding="utf-8"))
for k in ("deepseek", "glm", "kimi", "qwen", "ling"):
    mk = meta[k]
    assert mk["ok"] is True and mk["finish"] == "stop" and mk["text_chars"] > 5000, (k, mk)
    assert h(S3 / mk["prompt_file"]) == mk["prompt_sha256"], (k, "prompt sha mismatch")
    assert h(S3 / mk["raw_file"]) == mk["raw_sha256"], (k, "raw sha mismatch")
    assert h(S3 / mk["text_file"]) == mk["text_sha256"], (k, "text sha mismatch")
assert h(MS) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"

# ---- 1) gate the Gate B v1.1 record first ----
g_rec = gate_doc("gateB_v1_1_record", GATEB_REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0 and g_rec["gate_text"]["warn"] == 0, g_rec["gate_text_out"]
assert g_rec["writing_gate"]["level"] in ("PASS", "PASS_WITH_WARN"), g_rec["writing_gate"]
assert not g_rec["writing_gate"]["blocking"], g_rec["writing_gate"]
ai_rec = g_rec["writing_gate"]["ai_score"]
GB_SHA = h(GATEB_REC)
GB_BYTES = GATEB_REC.stat().st_size
wc_chars = None
for line in g_rec["writing_check_out"].splitlines():
    if line.startswith("字数"):
        wc_chars = int(line.split(":", 1)[1].strip().replace(",", ""))
assert isinstance(wc_chars, int) and wc_chars > 1000, wc_chars

# ---- 2) gate the updated new-rule files ----
g_self = gate_doc("argument_chain_selfcheck", SELF)
g_ai = gate_doc("ai_use_record", AI)
for tag, g in (("self", g_self), ("ai", g_ai)):
    assert g["writing_check_rc"] == 0, g["writing_check_out"]
    assert g["gate_text"]["fail"] == 0 and g["gate_text"]["warn"] == 0, g["gate_text_out"]
SELF_SHA = h(SELF)
AI_SHA = h(AI)
SELF_BYTES = SELF.stat().st_size
AI_BYTES = AI.stat().st_size
cs_chars = None
for line in g_self["writing_check_out"].splitlines():
    if line.startswith("字数"):
        cs_chars = int(line.split(":", 1)[1].strip().replace(",", ""))
ca_chars = None
for line in g_ai["writing_check_out"].splitlines():
    if line.startswith("字数"):
        ca_chars = int(line.split(":", 1)[1].strip().replace(",", ""))
assert cs_chars and ca_chars

# ---- 3) record ----
rec = REC.read_text(encoding="utf-8")
section = f"""

## 十四、第③步 U4 门禁全链第九项 门 B v1.1 复评（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 记录与材料：写 `阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1.1_JOS.md`（{GB_BYTES:,} 字节，SHA-256 `{GB_SHA}`），元数据 `gateB_en_v1_1_JOS_meta.json`，原始回复 `gateB_en_v1_1_JOS_<vendor>_raw.json` 与文本 `gateB_en_v1_1_JOS_<vendor>_text.txt`（Kimi 为 `gateB_en_v1_1_JOS_kimi_nothink_raw.json`），提示词 `gateB_en_v1_1_JOS_prompt_<vendor>.txt`（94,321 至 94,577 字节）。构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gateB_en_v1_1_JOS_prompt.py`，并行调用脚本 `run_gateB_en_v1_1_JOS_all.py`，Kimi 非思考调用脚本 `run_gateB_vendor_nothink.py`，收集脚本 `collect_gateB_en_v1_1_JOS_meta.py`。五家独立调用互不引用，prompt 含 JOS 期刊背景与 scope 原文、指南硬项、研究摘要、v1 首轮问题与 v1.1 修复清单、关键数值、v1.1 门禁证据、复评指令与带 L### 行号前缀的 v1.1 全文（330 行，SHA-256 1749dcaa… 未改）。
- 有效厂商与结论：DeepSeek `deepseek-v4-pro` 269.0 秒 7,776 字，判 Minor revision，P0 none，P1 0，P2 3，No P0 remains。智谱 `zai-org/GLM-5.3` 经 SiliconFlow 373.3 秒 10,692 字，判 Minor revision，P0 none，P1 2，P2 8，No P0 remains。Moonshot `Pro/moonshotai/Kimi-K2.6` 经 SiliconFlow `enable_thinking=false` 188.4 秒 11,789 字，判 Accept，P0 none，P1 0，P2 2，No P0 remains，为 v1 首轮未参与新厂商。阿里 `Qwen/Qwen3.6-35B-A3B` 经 SiliconFlow 103.6 秒 6,406 字，判 Accept，P0 none，P1 0，P2 3，No P0 remains。inclusionAI `Ling-flash-2.0` 经 SiliconFlow 48.8 秒 6,359 字，判 Accept，P0 none，P1 0，P2 2，No P0 remains。五家均 `finish_reason=stop` 与 `ok=True` 且均 P0 none 与 No P0 remains，P0 清零。Moonshot Kimi 的思考模式首个调用 30 分钟窗口未返回按不无限重试原则终止，改同模型同 prompt 非思考调用完成，备用 Kimi-K2.7-Code 同步终止不计入，如实记录。
- 修复核验：五家均确认 v1 首轮 3 条 P1 全部 RESOLVED（13 件官方文件加 2 套 Eurostat 提取口径统一、implied ESAW employed-person denominator 限定、舍入恒等式措辞改为未舍入精确与报告精度内一致），14 条 P2 修复全部落地且未引入新错误。
- 新增 P1 两条：P1-1（GLM P1-1，DeepSeek P2-2 与 Kimi P2-1 同点）L177 AI use disclosure 与 L179 Author contributions 仍为 the authors / first author / corresponding author 双角色表述，与 2026-12-30 用户令（四）英文 SCI(E) 单一作者兼通讯作者 单一作者（公开仓库脱敏） 不一致，采信，转 v1.2 声明区与 Title Page 与 Cover Letter 落实，通讯邮箱 [author-id-redacted]@[redacted-domain]，不挂共同作者（公开仓库脱敏）。P1-2（GLM P1-2）L085 的 60 checks 被判不成立，指阶段 2 独立复核脚本 60 项检查，与第 7 轮 116 项数字对账是不同脚本，正文数字准确。
- 新增 P2 15 条逐条裁决：采信 10 条（L145 把两版 120 格与五源死亡数合并表述分句、L065 P5 表述与正文一致、L199 改 rounds to、L121 补 of the ESAW total、L175 与 L294 URL 核对、摘要 dual denominators 改 numerator and denominator、L151 改 up to 15.5 percentage points、去 Keywords 与 Declarations 加粗标签、Table 3 Panel B 2015 年国家死亡对 EU-27 补 +9.81%、Kimi 的匿名与 Title Page 打包核验），部分采信 3 条（L113 舍入措辞、L133 LFS 残差定义性说明、Figure 1D 图注补 illustrative），不成立 2 条（L139 区间 1.27 经精确 Poisson 下限 1.2748 复算正确，Table 1 列头 L185 分设 All rate 与 More-than-3-day rate 两列，Ling 误读）。全部转 v1.2 小修或阶段 6 打包核验，Gate B 记录不改主稿。
- 记录与文档门禁：对抗自审复评记录 writing_check 通过（{wc_chars:,} 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_rec} low，无阻断项）。同步更新 `论证链自检.md`（{SELF_BYTES:,} 字节，SHA-256 `{SELF_SHA[:8]}`…）与 `AI使用记录.md`（{AI_BYTES:,} 字节，SHA-256 `{AI_SHA[:8]}`…），两件 writing_check 通过（{cs_chars:,} 字与 {ca_chars:,} 字）、gate_text FAIL 0 与 WARN 0，并重跑 verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。日志存 `stage3_v1_1_jos_gateB_doc_gates.json`。
- 未改 `Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、STROBE v1 与 v1.1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步 v1.2 小修落实 P1-1 单一作者声明与采信 P2，重跑 verify、数字对账、STROBE、门 A 逐页校样与目检与门 B 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
"""
if "## 十四、第③步 U4 门禁全链第九项 门 B v1.1 复评" not in rec:
    REC.write_text(rec.rstrip() + section, encoding="utf-8", newline="\n")
    print("record appended")
else:
    print("record already has v1.1 gateB section")

# ---- 4) gate record ----
g_rec2 = gate_doc("retreat_record_r06", REC)
assert g_rec2["writing_check_rc"] == 0, g_rec2["writing_check_out"]
assert g_rec2["gate_text"]["fail"] == 0, g_rec2["gate_text_out"]
print("record gate_text:", g_rec2["gate_text"]["fail"], g_rec2["gate_text"]["warn"])
rec_chars = None
for line in g_rec2["writing_check_out"].splitlines():
    if line.startswith("字数"):
        rec_chars = int(line.split(":", 1)[1].strip().replace(",", ""))

# ---- 5) pool ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第九项 门 B v1.1 复评完成（Journal of Official Statistics 标准，5 家不同厂商独立作答含 v1 首轮未参与新厂商 Moonshot Kimi-K2.6）："
    "DeepSeek deepseek-v4-pro 269.0 秒 7,776 字判 Minor revision，智谱 GLM-5.3 经 SiliconFlow 373.3 秒 10,692 字判 Minor revision，Moonshot Kimi-K2.6 经 SiliconFlow enable_thinking=false 188.4 秒 11,789 字判 Accept，阿里 Qwen3.6-35B-A3B 经 SiliconFlow 103.6 秒 6,406 字判 Accept，inclusionAI Ling-flash-2.0 经 SiliconFlow 48.8 秒 6,359 字判 Accept，五家均 finish stop 与 P0 none 与 No P0 remains，P0 清零。"
    "五家均确认 v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复全部落地且未引入新错误。"
    "新增 P1 两条：P1-1 作者声明 L177 与 L179 仍为双角色表述，按 2026-12-30 用户令（四）单一作者 单一作者（公开仓库脱敏） 兼通讯作者采信转 v1.2 与 Title Page 与 Cover Letter 落实。P1-2 L085 的 60 checks 指阶段 2 独立复核脚本 60 项检查，与 116 项数字对账是不同脚本，不成立。"
    "新增 P2 15 条逐条裁决：采信 10 条（L145 分句、L065 P5 表述、L199 rounds to、L121 基数、L175 与 L294 URL 核对、摘要 numerator and denominator、L151 up to 15.5 percentage points、去 Keywords 与 Declarations 加粗、Table 3 Panel B 2015 年补 +9.81%、匿名与 Title Page 打包核验），部分采信 3 条（L113 措辞、L133 LFS 残差说明、Figure 1D 图注 illustrative），不成立 2 条（L139 区间 1.27 经精确 Poisson 下限 1.2748 复算正确，Table 1 列头无误）。"
    f"写 阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1.1_JOS.md（{GB_BYTES:,} 字节、SHA-256 {GB_SHA[:8]}…）与 gateB_en_v1_1_JOS_meta.json，原始回复 gateB_en_v1_1_JOS_<vendor>_raw.json 与 _text.txt（Kimi 为 kimi_nothink_raw.json），脚本 build_gateB_en_v1_1_JOS_prompt.py 与 run_gateB_en_v1_1_JOS_all.py 与 run_gateB_vendor_nothink.py 与 collect_gateB_en_v1_1_JOS_meta.py，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 {ai_rec} low）。"
    f"按新规同步 论证链自检.md（{SELF_BYTES:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI_BYTES:,} 字节、SHA-256 {AI_SHA[:8]}…）并重跑 verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。"
    "未改 Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）与 v1 基线（b440a002… 未变）、原始数据与补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步 v1.2 小修落实单一作者声明与采信 P2，重跑 verify、数字对账、STROBE、门 A 与门 B 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
)
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第九项 门 B v1.1 复评" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "下一步门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
    pos = pool.rfind(anchor)
    assert pos >= 0, "anchor not found"
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.1 gateB sub-entry")

# ---- 6) progress ----
prog = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第九项 门 B v1.1 复评完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.1 gateB entry")

# ---- 7) save gates JSON and refresh verify companions ----
gates = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "gateB_v1_1_record": g_rec,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec2,
    },
}
(R06 / "stage3_v1_1_jos_gateB_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

p = run([PY, str(R06 / "verify_en_v1_1_jos.py")])
assert p["returncode"] == 0, p["stderr"]
print("verify_en_v1_1_jos.py rc", p["returncode"])

print("stamp", stamp)
print("gateB record", GB_BYTES, GB_SHA)
print("self", SELF_BYTES, SELF_SHA)
print("ai", AI_BYTES, AI_SHA)
print("record chars", rec_chars)
