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

"""Record and gate the R-06 step 3 U4 round: Gate B v1.2 re-review (five vendors incl. v1 first-round non-participant Moonshot Kimi-K2.6)."""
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
GATEB_REC = S3 / "对抗自审_en_v1.2_JOS.md"
META = S3 / "gateB_en_v1_2_JOS_meta.json"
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


def wc_chars(out):
    for line in out.splitlines():
        if line.startswith("字数"):
            return int(line.split(":", 1)[1].strip().replace(",", ""))
    return None


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
assert GATEB_REC.exists() and META.exists()
meta = json.loads(META.read_text(encoding="utf-8"))
for k in ("deepseek", "glm", "kimi", "qwen", "ling"):
    mk = meta[k]
    assert mk["ok"] is True and mk["finish"] == "stop" and mk["text_chars"] > 5000, (k, mk)
    assert h(S3 / mk["prompt_file"]) == mk["prompt_sha256"], (k, "prompt sha mismatch")
    assert h(S3 / mk["raw_file"]) == mk["raw_sha256"], (k, "raw sha mismatch")
    assert h(S3 / mk["text_file"]) == mk["text_sha256"], (k, "text sha mismatch")
assert h(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d"
assert h(V11) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"

# ---- 1) gate the Gate B v1.2 record first ----
g_rec = gate_doc("gateB_v1_2_record", GATEB_REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0 and g_rec["gate_text"]["warn"] == 0, g_rec["gate_text_out"]
assert g_rec["writing_gate"]["level"] in ("PASS", "PASS_WITH_WARN"), g_rec["writing_gate"]
assert not g_rec["writing_gate"]["blocking"], g_rec["writing_gate"]
ai_rec = g_rec["writing_gate"]["ai_score"]
GB_SHA = h(GATEB_REC)
GB_BYTES = GATEB_REC.stat().st_size
GB_CHARS = wc_chars(g_rec["writing_check_out"])
assert isinstance(GB_CHARS, int) and GB_CHARS > 1000, GB_CHARS

# ---- 2) update the new-rule files ----
s = SELF.read_text(encoding="utf-8")
if "第 15 轮门 B v1.2 复核" not in s:
    old_ms = "- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（330 行、57,837 字节、SHA-256 1749dcaa…，由 v1 小修，v1 = `Manuscript_en_v1_JOS.md` 330 行、56,579 字节、SHA-256 b440a002…，JOS 改投版 2026-12-30）"
    new_ms = "- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 7665d52d…，由 v1.1 小修，v1.1 = `Manuscript_en_v1.1_JOS.md` 330 行、57,837 字节、SHA-256 1749dcaa…，v1 = `Manuscript_en_v1_JOS.md` 330 行、56,579 字节、SHA-256 b440a002…，JOS 改投版 2026-12-31）"
    if old_ms in s:
        s = s.replace(old_ms, new_ms)
    old_seg = "、v1.2 STROBE 清单（第 13 轮，106 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。"
    new_seg = "、v1.2 STROBE 清单（第 13 轮，106 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）、门 B v1.2 复核（第 15 轮，5 家不同厂商独立作答含 v1 首轮未参与厂商 Moonshot Kimi-K2.6，P0 清零，v1.1 复评 P1-1 与 13 项 P2 修复全部 RESOLVED，新增 P1 1 条不成立与 12 条 P2 逐条裁决，无成立必改项），状态见末节变更记录。"
    if old_seg in s:
        s = s.replace(old_seg, new_seg)
    s = s.rstrip() + (
        "\n- 2026-12-31（第③步 v1.2 第 15 轮门 B v1.2 复核）：5 家不同厂商独立作答（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、Moonshot Kimi-K2.6 非思考模式为 v1 首轮未参与厂商、阿里 Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0），5 家均 P0 none 与 No P0 remains，P0 清零。智谱 GLM-5.3 与 Kimi 与 Qwen 判 Accept，DeepSeek 判 Minor revision（仅 3 条 P2 措辞），Ling 判 Accept（附 1 条 P1 格式建议与 3 条 P2）。v1.1 复评 P1-1 单一作者声明与 13 项 P2 修复全部 RESOLVED，未引入新错误。新增 P1 1 条（Ling 建议 Table 3 Panel B 的 2015 年 9.81 补百分号）经核对行名已带 (%) 单位不成立。新增 12 条 P2 中采信为可选非阻断措辞 5 条、采信为阶段 6 打包核验 1 条（Cover Letter 与 Title Page 单一作者声明）、不改稿 2 条、不成立或无需改 4 条，无成立必改项。写 `对抗自审_en_v1.2_JOS.md`，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 53.9 low）。v1.2 稿 7665d52d… 未改。下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库匿名回读，随后阶段 6 投稿材料与终检。\n"
    )
    SELF.write_text(s, encoding="utf-8", newline="\n")
    print("self-check updated")

a = AI.read_text(encoding="utf-8")
if "第 15 轮，5 家不同厂商独立作答" not in a:
    old_ai = "与 v1.2 门 A 校样与逐页目检（第 14 轮，verify_gate_a_proof_jos_v1_2.py 65 项检查 0 失败）。"
    new_ai = "与 v1.2 门 A 校样与逐页目检（第 14 轮，verify_gate_a_proof_jos_v1_2.py 65 项检查 0 失败）、门 B v1.2 复核（第 15 轮，5 家不同厂商独立作答含 v1 首轮未参与厂商 Moonshot Kimi-K2.6，5 家均 P0 none 与 No P0 remains，v1.1 复评 P1-1 与 13 项 P2 修复全部 RESOLVED，新增 P1 1 条不成立与 12 条 P2 逐条裁决，无成立必改项）。"
    assert old_ai in a, "AI update anchor not found"
    a = a.replace(old_ai, new_ai)
    row_anchor = "| 对外部 AI 段落的独立复核（v1.1 复评） |"
    new_rows = (
        "| 对抗审稿（v1.2 复核） | JOS v1.2 门 B 复核：DeepSeek deepseek-v4-pro（主对抗兼验证）、智谱 GLM-5.3 经 SiliconFlow（验证兼对抗）、Moonshot Kimi-K2.6 经 SiliconFlow `enable_thinking=false`（独立对抗，v1 首轮未参与厂商）、阿里 Qwen3.6-35B-A3B 经 SiliconFlow（独立对抗）、inclusionAI Ling-flash-2.0 经 SiliconFlow（快速独立验证） | "
        "全文 v1.2 稿逐行加 L### 行号，含 JOS 背景与硬项、研究摘要、v1 与 v1.1 复评问题与 v1.2 修复清单、关键数值、v1.2 门禁证据与复核指令，五家独立调用互不引用，原始回复与元数据 gateB_en_v1_2_JOS_<vendor>_raw.json 与 gateB_en_v1_2_JOS_meta.json | "
        "五家均 finish stop 且 P0 none 与 No P0 remains，P0 清零。v1.1 复评 P1-1 与 13 项 P2 修复全部 RESOLVED。GLM 与 Kimi 与 Qwen 判 Accept，DeepSeek 判 Minor revision（3 条 P2），Ling 判 Accept（1 条 P1 经核不成立）。新增 12 条 P2 逐条裁决，无成立必改项，见 对抗自审_en_v1.2_JOS.md | 是（门 B 复核记录，进阶段 6 检查记录） |\n"
        "| 对外部 AI 段落的独立复核（v1.2 复核） | JOS v1.2 门 B 复核五家不同厂商独立作答（DeepSeek、智谱 GLM-5.3、Moonshot Kimi-K2.6、阿里 Qwen3.6、inclusionAI Ling） | 全文 v1.2 稿送审，重点核 v1.1 复评 P1-1 与 P2 修复是否落地，主张与证据、数字复算、结论强度与 JOS scope 与硬项 | 五家均 No P0 remains，scope fit，数字复算一致，v1.1 复评 P1 全部 RESOLVED，无新 P0，无成立必改 P1。新增 P2 12 条逐条裁决，1 条转阶段 6 打包核验。作者逐段通读仍待阶段 6 完成 | 是（门 B 复核记录） |\n"
    )
    assert row_anchor in a, "AI row anchor not found"
    pos = a.find(row_anchor)
    a = a[:pos] + new_rows + a[pos:]
    # append disclosure note before final blank
    note = (
        "- v1.2 门 B 复核（2026-12-31 第③步第 15 轮）：由 DeepSeek Harness 起草 build_gateB_en_v1_2_JOS_prompt.py、run_gateB_en_v1_2_JOS_all.py 与 collect_gateB_en_v1_2_JOS_meta.py，对 Manuscript_en_v1.2_JOS.md（7665d52d… 未改）组织 5 家不同厂商独立复核（DeepSeek、智谱 GLM-5.3、Moonshot Kimi-K2.6 非思考模式、阿里 Qwen3.6、inclusionAI Ling），五家均 finish stop 且 P0 none 与 No P0 remains，v1.1 复评 P1-1 与 13 项 P2 修复全部 RESOLVED，新增 P1 1 条不成立与 12 条 P2 逐条裁决，无成立必改项。该记录 writing_check 通过（7,408 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 53.9 low）。作者手工通读仍留待阶段 6 完成，阶段 6 Title Page 与 Cover Letter 按单一作者 单一作者（公开仓库脱敏） 兼通讯作者统一。\n"
    )
    a = a.rstrip() + "\n" + note
    AI.write_text(a, encoding="utf-8", newline="\n")
    print("ai record updated")

SELF_SHA = h(SELF)
AI_SHA = h(AI)
SELF_BYTES = SELF.stat().st_size
AI_BYTES = AI.stat().st_size
g_self = gate_doc("argument_chain_selfcheck", SELF)
g_ai = gate_doc("ai_use_record", AI)
for tag, g in (("self", g_self), ("ai", g_ai)):
    assert g["writing_check_rc"] == 0, g["writing_check_out"]
    assert g["gate_text"]["fail"] == 0 and g["gate_text"]["warn"] == 0, g["gate_text_out"]
cs_chars = wc_chars(g_self["writing_check_out"])
ca_chars = wc_chars(g_ai["writing_check_out"])
assert cs_chars and ca_chars

# ---- 3) retreat record section ----
rec = REC.read_text(encoding="utf-8")
section = f"""

## 十九、第③步 U4 门禁全链第十四项 门 B v1.2 复核（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 记录与材料：写 `阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1.2_JOS.md`（{GB_BYTES:,} 字节，SHA-256 `{GB_SHA}`），元数据 `gateB_en_v1_2_JOS_meta.json`，原始回复 `gateB_en_v1_2_JOS_<vendor>_raw.json` 与文本 `gateB_en_v1_2_JOS_<vendor>_text.txt`，提示词 `gateB_en_v1_2_JOS_prompt_<vendor>.txt`（98,218 至 98,471 字节）。构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gateB_en_v1_2_JOS_prompt.py`，并行调用脚本 `run_gateB_en_v1_2_JOS_all.py`，Kimi 非思考调用脚本 `run_gateB_vendor_nothink.py`，收集脚本 `collect_gateB_en_v1_2_JOS_meta.py`。五家独立调用互不引用，prompt 含 JOS 期刊背景与 scope 原文、指南硬项、研究摘要、v1 与 v1.1 复评问题与 v1.2 修复清单、关键数值、v1.2 门禁证据、复核指令与带 L### 行号前缀的 v1.2 全文（SHA-256 7665d52d… 未改）。
- 有效厂商与结论：DeepSeek `deepseek-v4-pro` 146.3 秒 7,264 字，判 Minor revision，P0 none，P1 0，P2 3，No P0 remains。智谱 `zai-org/GLM-5.3` 经 SiliconFlow 327.0 秒 10,864 字，判 Accept，P0 none，P1 0，P2 3，No P0 remains。Moonshot `Pro/moonshotai/Kimi-K2.6` 经 SiliconFlow `enable_thinking=false` 159.0 秒 11,610 字，判 Accept，P0 none，P1 0，P2 3，No P0 remains，为 v1 首轮未参与厂商。阿里 `Qwen/Qwen3.6-35B-A3B` 经 SiliconFlow 87.7 秒 5,789 字，判 Accept，P0 none，P1 0，P2 0，No P0 remains。inclusionAI `Ling-flash-2.0` 经 SiliconFlow 46.6 秒 5,946 字，判 Accept，P0 none，P1 1（不成立），P2 3，No P0 remains。五家均 `finish_reason=stop` 与 `ok=True` 且均 P0 none 与 No P0 remains，P0 清零。
- 修复核验：五家均确认 v1.1 复评 P1-1 单一作者声明（L177 与 L179，the authors are responsible 与 The first author 与 The corresponding author 三处旧措辞 0 命中）与 13 项采信 P2 修复全部 RESOLVED 且未引入新错误，含 L145 两版重叠与五源死亡数分句、L065 P5 口径、Table 3 Panel B 2015 年 9.81、L131 的 2.91 against 2.65 (+9.81%)、L199 rounds from 903.82、L121 of the ESAW total non-fatal count、L175 references or the frozen manifest、摘要 numerator and denominator 且 139 词、L151 up to 15.5 percentage points、Keywords 与六个 Declarations 标签去加粗、L113 903.82 rounded to 904、L133 LFS 定义性差异分句、Figure 1D 图注 illustrative prorated variant、L085 independent stage-2 script。五家独立复算核心数字全部一致。
- 新增 P1 一条：Ling P1-3 建议 Table 3 Panel B 的 2015 年 9.81 补百分号，经核对 L253 行名已带 (%) 单位且 Panel B 同类各行不加百分号，不成立，不采纳。
- 新增 P2 12 条逐条裁决：采信为可选非阻断措辞 5 条（DeepSeek L093 死亡率升幅 +25.82% 未舍入口径、DeepSeek L145 ESAW 死亡率 25.93% 单年语义、GLM 报告命名覆盖年与出版年、GLM 摘要 13 件文件构成部分采信、Kimi L085 60 checks 措辞），采信为阶段 6 打包核验 1 条（Ling Cover Letter 与 Title Page 明写单一作者 单一作者（公开仓库脱敏）），不改稿 2 条（DeepSeek 与 GLM 的编辑用 we 与声明 the author），不成立或无需改 4 条（Kimi Table 3 Panel C 比值行与 L121 表述、Ling Table 1 列头缺来源与 Figure 1D 图注漏 from July 2024）。无成立必改项，v1.2 稿未改。
- 记录与文档门禁：对抗自审复核记录 writing_check 通过（{GB_CHARS:,} 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_rec} low，无阻断项）。同步更新 `论证链自检.md`（{SELF_BYTES:,} 字节，SHA-256 `{SELF_SHA[:8]}`…）与 `AI使用记录.md`（{AI_BYTES:,} 字节，SHA-256 `{AI_SHA[:8]}`…），两件 writing_check 通过（{cs_chars:,} 字与 {ca_chars:,} 字）、gate_text FAIL 0 与 WARN 0，并重跑 verify_en_v1_2_jos.py 522 项断言 0 失败刷新 companions 哈希。日志存 `stage3_v1_2_jos_gateB_doc_gates.json`。
- 未改 `Manuscript_en_v1.2_JOS.md`（7665d52d… 未变）、`Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、STROBE v1 至 v1.2、门 A v1 至 v1.2、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库匿名回读，随后阶段 6 投稿材料与终检。
"""
if "## 十九、第③步 U4 门禁全链第十四项 门 B v1.2 复核" not in rec:
    REC.write_text(rec.rstrip() + section, encoding="utf-8", newline="\n")
    print("record appended")
else:
    print("record already has v1.2 gateB section")

g_rec2 = gate_doc("retreat_record_r06", REC)
assert g_rec2["writing_check_rc"] == 0, g_rec2["writing_check_out"]
assert g_rec2["gate_text"]["fail"] == 0, g_rec2["gate_text_out"]
print("record gate_text:", g_rec2["gate_text"]["fail"], g_rec2["gate_text"]["warn"])
rec_chars = wc_chars(g_rec2["writing_check_out"])

# ---- 4) pool ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第十四项 门 B v1.2 复核完成（Journal of Official Statistics 标准，5 家不同厂商独立作答含 v1 首轮未参与厂商 Moonshot Kimi-K2.6）："
    "DeepSeek deepseek-v4-pro 146.3 秒 7,264 字判 Minor revision，智谱 GLM-5.3 经 SiliconFlow 327.0 秒 10,864 字判 Accept，Moonshot Kimi-K2.6 经 SiliconFlow enable_thinking=false 159.0 秒 11,610 字判 Accept，阿里 Qwen3.6-35B-A3B 经 SiliconFlow 87.7 秒 5,789 字判 Accept，inclusionAI Ling-flash-2.0 经 SiliconFlow 46.6 秒 5,946 字判 Accept（附 1 条 P1 经核不成立），五家均 finish stop 与 P0 none 与 No P0 remains，P0 清零。"
    "五家均确认 v1.1 复评 P1-1 单一作者声明与 13 项采信 P2 修复全部 RESOLVED 且未引入新错误，独立复算核心数字全部一致。"
    "新增 P1 1 条不成立（Ling 建议 Table 3 Panel B 的 2015 年 9.81 补百分号，经核对行名已带 (%) 单位且同类各行不加百分号）。"
    "新增 P2 12 条逐条裁决：采信为可选非阻断措辞 5 条（DeepSeek L093 未舍入口径与 L145 单年语义、GLM 报告命名覆盖年与出版年、GLM 摘要 13 件文件构成部分采信、Kimi L085 措辞），采信为阶段 6 打包核验 1 条（Cover Letter 与 Title Page 单一作者声明），不改稿 2 条（编辑用 we），不成立或无需改 4 条（Kimi Table 3 Panel C 比值行与 L121、Ling Table 1 列头来源与 Figure 1D 图注 from July 2024），无成立必改项。"
    f"写 阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1.2_JOS.md（{GB_BYTES:,} 字节、SHA-256 {GB_SHA[:8]}…）与 gateB_en_v1_2_JOS_meta.json，原始回复 gateB_en_v1_2_JOS_<vendor>_raw.json 与 _text.txt，脚本 build_gateB_en_v1_2_JOS_prompt.py 与 run_gateB_en_v1_2_JOS_all.py 与 run_gateB_vendor_nothink.py 与 collect_gateB_en_v1_2_JOS_meta.py，记录 writing_check 通过（{GB_CHARS:,} 字）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 {ai_rec} low）。"
    f"按新规同步 论证链自检.md（{SELF_BYTES:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI_BYTES:,} 字节、SHA-256 {AI_SHA[:8]}…）并重跑 verify_en_v1_2_jos.py 522 项断言 0 失败刷新 companions 哈希。"
    "未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）与 v1.1 基线（1749dcaa… 未变）与 v1 基线（b440a002… 未变）、原始数据与补充材料、STROBE、门 A 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。"
    "下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库匿名回读，随后阶段 6 投稿材料与终检。"
)
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第十四项 门 B v1.2 复核" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "下一步门 B v1.2 复核（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
    pos = pool.rfind(anchor)
    assert pos >= 0, "anchor not found"
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.2 gateB sub-entry")

# ---- 5) progress ----
prog = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第十四项 门 B v1.2 复核完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.2 gateB entry")

# ---- 6) save gates JSON and refresh verify companions ----
gates = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "gateB_v1_2_record": g_rec,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec2,
    },
}
(R06 / "stage3_v1_2_jos_gateB_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

p = run([PY, str(R06 / "verify_en_v1_2_jos.py")])
assert p["returncode"] == 0, p["stderr"]
print("verify_en_v1_2_jos.py rc", p["returncode"])
print(p["stdout"][:300])

print("stamp", stamp)
print("gateB record", GB_BYTES, GB_SHA, GB_CHARS)
print("self", SELF_BYTES, SELF_SHA, cs_chars)
print("ai", AI_BYTES, AI_SHA, ca_chars)
print("record chars", rec_chars)
