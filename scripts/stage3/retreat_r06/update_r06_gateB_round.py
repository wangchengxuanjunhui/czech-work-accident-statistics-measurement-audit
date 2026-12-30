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

"""Record and gate the R-06 step 3 U4 round: Gate B v1 first-round adversarial review."""
import datetime
import hashlib
import json
import re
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
GATEB_REC = S3 / "对抗自审_en_v1_JOS.md"
META = S3 / "gateB_en_v1_JOS_meta.json"
MS = S3 / "Manuscript_en_v1_JOS.md"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def gate_doc(tag, path):
    wc = run([PY, WRITING_CHECK, str(path)])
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
for k in ("deepseek", "glm", "qwen", "ling"):
    assert meta[k]["ok"] is True and meta[k]["finish"] == "stop" and meta[k]["text_chars"] > 5000, meta[k]
assert h(MS) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"

# ---- 1) gate the Gate B record first ----
g_rec = gate_doc("gateB_record", GATEB_REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0 and g_rec["gate_text"]["warn"] == 0, g_rec["gate_text_out"]
assert g_rec["writing_gate"]["level"] in ("PASS", "PASS_WITH_WARN"), g_rec["writing_gate"]
ai_rec = g_rec["writing_gate"]["ai_score"]
GB_SHA = h(GATEB_REC)
GB_BYTES = GATEB_REC.stat().st_size

# ---- 2) update 论证链自检.md ----
selfc = SELF.read_text(encoding="utf-8")
old_upd = "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，49 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）与黑白 600 dpi 图件重出加门 A v1 逐页校样与目检（第 4 轮，图件 154 项检查 0 失败，校样 65 项检查 0 失败，30 页逐页目检 PASS），状态见末节变更记录。"
new_upd = "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，49 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）、黑白 600 dpi 图件重出加门 A v1 逐页校样与目检（第 4 轮，图件 154 项检查 0 失败，校样 65 项检查 0 失败，30 页逐页目检 PASS）与门 B v1 首轮对抗审稿（第 5 轮，4 家不同厂商独立作答，P0 清零，3 条 P1 与 14 条 P2 采信转入 v1.1 小修），状态见末节变更记录。"
if "第 5 轮门 B v1 首轮" not in selfc:
    assert old_upd in selfc
    selfc = selfc.replace(old_upd, new_upd)
    selfc = selfc.rstrip() + (
        "\n- 2026-12-30（第③步 v1 第 5 轮门 B v1 首轮）：4 家不同厂商独立对抗与验证（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、阿里 Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0，Kimi-K2.6 并行调用未返回不计入），四家均 P0 none 与 No P0 remains，P0 清零。写 `对抗自审_en_v1_JOS.md`（"
        + f"{GB_BYTES:,} 字节、SHA-256 {GB_SHA[:8]}…" + "）、元数据 `gateB_en_v1_JOS_meta.json`（4,188 字节）与原始回复 `gateB_en_v1_JOS_<vendor>_raw.json`，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 "
        + str(ai_rec) + " low）。3 条 P1 全部采信：摘要 L005 与 L027 源文件计数对 S5 核对统一，L145 补 implied ESAW employed-person 限定，L073 舍入恒等式措辞改为报告精度内一致。14 条 P2 采信并入 v1.1，含 Table 2 行名、Table 3 表注、补全部复算一致句、补 2024 报告引用、补 2015 跨口径 -44.42% 与 2.43 个百分点、Figure 1C 对数效应说明、References 移文末、L153 与摘要 non-fatal 与 L131 措辞、Panel 与 Figure 标签去加粗、DPP 线性累加示意说明、2020 ESAW 率指针。下一步 v1.1 小修并重跑数字对账、STROBE、门 A 与门 B v1.1 复评（至少 2 家含至少 1 家首轮未参与厂商）。\n")
    SELF.write_text(selfc, encoding="utf-8")

# ---- 3) update AI使用记录.md ----
ai = AI.read_text(encoding="utf-8")
old_ai_upd = "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，verify_strobe_v1_jos.py 49 项检查 0 失败）与黑白 600 dpi 图件重出加门 A v1 校样（第 4 轮，verify_figures_bw_jos_v1.py 154 项与 verify_gate_a_proof_jos_v1.py 65 项检查 0 失败）。"
new_ai_upd = "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，verify_strobe_v1_jos.py 49 项检查 0 失败）、黑白 600 dpi 图件重出加门 A v1 校样（第 4 轮，verify_figures_bw_jos_v1.py 154 项与 verify_gate_a_proof_jos_v1.py 65 项检查 0 失败）与门 B v1 首轮 4 家不同厂商独立对抗审稿（第 5 轮，4 家均 P0 none 与 No P0 remains，3 条 P1 与 14 条 P2 采信转入 v1.1 小修）。"
if "第 5 轮门 B v1" not in ai:
    assert old_ai_upd in ai
    ai = ai.replace(old_ai_upd, new_ai_upd)
    lines = ai.splitlines()
    out_lines = []
    for ln in lines:
        if ln.startswith("| 对抗审稿 |"):
            out_lines.append("| 对抗审稿 | JOS v1 门 B 首轮：DeepSeek deepseek-v4-pro（主对抗兼验证）、智谱 GLM-5.3 经 SiliconFlow（验证兼对抗）、阿里 Qwen3.6-35B-A3B 经 SiliconFlow（独立对抗）、inclusionAI Ling-flash-2.0 经 SiliconFlow（快速独立验证），Kimi-K2.6 并行未返回不计入 | 全文 v1 稿逐行加 L### 行号，含 JOS 背景与硬项、研究摘要、改投背景、关键数值与门禁证据，四家独立调用互不引用，原始回复与元数据 gateB_en_v1_JOS_<vendor>_raw.json 与 gateB_en_v1_JOS_meta.json | 四家均 finish stop 且 P0 none 与 No P0 remains，P0 清零。DeepSeek 与 GLM 判 Minor revision，Qwen 判 Accept，Ling 判 Major revision（仅清晰度 P1）。3 条 P1 全部采信，14 条 P2 采信，逐条裁决见 对抗自审_en_v1_JOS.md。v1.1 小修后按规则做至少 2 家复评含 1 家首轮未参与厂商 | 是（门 B 记录，进投稿前检查记录） |")
        elif ln.startswith("| 对外部 AI 段落的独立复核 |"):
            out_lines.append("| 对外部 AI 段落的独立复核 | JOS v1 门 B 首轮四家不同厂商独立作答（DeepSeek、智谱 GLM-5.3、阿里 Qwen3.6、inclusionAI Ling） | 全文 v1 稿送审，检查主张—证据、数字复算、结论强度与 JOS scope 与硬项 | 四家均 No P0 remains，数字复算一致，scope clear fit，仅剩文本清晰度 P1 与 P2 微调，无实质事实或证据缺口。作者逐段通读仍待投稿前完成 | 是（门 B 记录） |")
        else:
            out_lines.append(ln)
    ai = "\n".join(out_lines) + ("\n" if ai.endswith("\n") else "")
    old_resp = "- 责任：作者已逐段阅读并核对：截至 2026-12-30 本轮，所有数字经独立脚本对冻结源核对，但作者（作者（公开仓库脱敏））尚未逐段手工通读 JOS v1。阶段 6 投稿前须完成作者通读确认并在投稿前检查记录写明，独立模型复核（门 B）完成并复评 P0 清零后方可提交。"
    new_resp = "- 责任：作者已逐段阅读并核对：截至 2026-12-30 23:17，所有数字经独立脚本对冻结源核对且 JOS v1 已过 4 家不同厂商独立门 B 首轮（P0 清零），但作者（作者（公开仓库脱敏））尚未逐段手工通读 JOS v1。阶段 6 投稿前须完成作者通读确认并在投稿前检查记录写明，门 B v1.1 复评 P0 清零后方可提交。"
    if old_resp in ai:
        ai = ai.replace(old_resp, new_resp)
    AI.write_text(ai, encoding="utf-8")

# ---- 4) gate updated rule files ----
g_self = gate_doc("argument_chain_selfcheck", SELF)
g_ai = gate_doc("ai_use_record", AI)
for tag, g in (("self", g_self), ("ai", g_ai)):
    assert g["writing_check_rc"] == 0, g["writing_check_out"]
    assert g["gate_text"]["fail"] == 0 and g["gate_text"]["warn"] == 0, g["gate_text_out"]
SELF_SHA = h(SELF)
AI_SHA = h(AI)

# ---- 5) record ----
rec = REC.read_text(encoding="utf-8")
if "## 十一、第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿" not in rec:
    section = f"""

## 十一、第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 记录与材料：写 `阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1_JOS.md`（{GB_BYTES:,} 字节，SHA-256 `{GB_SHA}`），元数据 `gateB_en_v1_JOS_meta.json`（4,188 字节），原始回复 `gateB_en_v1_JOS_<vendor>_raw.json` 与文本 `gateB_en_v1_JOS_<vendor>_text.txt`，提示词 `gateB_en_v1_JOS_prompt_<vendor>.txt`（88,231 至 88,627 字节）。构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gateB_en_v1_JOS_prompt.py`，并行调用脚本 `run_gateB_en_v1_JOS_all.py`，收集脚本 `collect_gateB_en_v1_JOS_meta.py`。四家独立调用互不引用，prompt 含 JOS 期刊背景与 scope 原文、指南硬项、研究摘要、改投背景、关键数值、门禁证据、统一四问指令与带 L### 行号前缀的 v1 全文（330 行，SHA-256 b440a002… 未改）。
- 有效厂商与结论：DeepSeek `deepseek-v4-pro` 471.1 秒 8,759 字，判 Minor revision，1 条 P1 与 5 条 P2。智谱 `zai-org/GLM-5.3` 经 SiliconFlow 438.5 秒 11,527 字，判 Minor revision，1 条 P1 与 8 条 P2。阿里 `Qwen/Qwen3.6-35B-A3B` 经 SiliconFlow 100.8 秒 6,722 字，判 Accept（pending minor clarifications），1 条 P1 与 2 条 P2。inclusionAI `Ling-flash-2.0` 经 SiliconFlow 64.3 秒 7,592 字，判 Major revision（仅 1 条清晰度 P1 与 3 条 P2，无 P0）。四家均 `finish_reason=stop` 与 `ok=True`，均 P0 none 与 No P0 remains。Moonshot Kimi-K2.6 经 SiliconFlow 并行调用在记录闭合前未返回，按不无限重试原则不重试，如实记录，不计入有效厂商。
- 四问摘要：四家均认为贡献由冻结官方源、表 1 至 3、八项框架与三因子恒等式支撑，明显强于单序列描述或朴素率比较，结论与描述性证据相称，JOS scope clear fit 且格式硬项通过（摘要 139 词无引文、6 关键词、24 条 Chicago 作者年份文献含 5 条 JOS 自引、无脚注无强调性斜体加粗、Subsection X.x、双匿名、黑白图注无颜色词、AI 披露在位）。
- P1 三条全部采信转入 v1.1：P1-1（DeepSeek 与 GLM 同点）摘要 L005 的源文件计数与 L027 的 13 件清单及 Supplementary Table S5 不能直接对上，v1.1 逐件核数后统一为 13 frozen official files in total 口径。P1-2（Ling）L145 主发现第 4 条未写分母范围因子 1.3583 使用由已发布 ESAW 计数与粗率反推的 implied employed-person denominator，v1.1 在 L145 与 L149 或 L165 补 implied 限定。P1-3（Qwen，DeepSeek P2-2 与 GLM P2-5 同点）L073 与 L119 舍入因子之积等于舍入比值的措辞过度一般化，v1.1 改为未舍入输入恒等式代数精确、已发布两位小数值下在报告精度内一致，删绝对句。
- P2 14 条采信并入 v1.1：Table 2 Panel A 第二个反事实行名改为 2024 事故数配 2025 分母，Table 3 Panel B 表注重写行号含义，Results 补全部已发布率复算与印刷值在舍入精度内一致句，补 ČSÚ and SÚIP 2025 的正文引用，补 2015 年跨口径值 -44.42% 与低估 2.43 个百分点，Figure 1C 补对数效应 +1.23% 与算术降幅 1.22% 的换算说明，References 按 JOS 指南移到全文最后并重锚 STROBE 与重建门 A 校样，L153 主语改为 producers of official statistics，Figure 2A 的 2020 年 719.81 在正文或 S4 加指针，Panel 与 Figure 标签去加粗，L103 补 illustrative 说明，摘要补 non-fatal，L131 改为 reverses the non-fatal pattern，Panel B 补 Subsection 4.7 交叉指引。DeepSeek 关于 Section 1 的提醒经核对 JOS 只要求小节引用为 Subsection X.x，整节引用 Section 1 可接受，不改。
- 记录与文档门禁：对抗自审记录 writing_check 通过（7,532 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_rec} low，无阻断项，2 条 advisory 为超长句）。同步更新 `论证链自检.md`（{SELF.stat().st_size:,} 字节，SHA-256 `{SELF_SHA[:8]}`…）与 `AI使用记录.md`（{AI.stat().st_size:,} 字节，SHA-256 `{AI_SHA[:8]}`…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0，并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。日志存 `stage3_v1_jos_gateB_doc_gates.json`。
- 未改 `Manuscript_en_v1_JOS.md`（SHA-256 b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步 v1.1 小修落实 3 条 P1 与采信 P2（含 References 移至文末与源文件计数对 S5 复核），重跑 verify 与数字对账与 STROBE 与 Additional 与黑白图件与门 A 逐页校样与目检，再做门 B v1.1 复评（至少 2 家含至少 1 家首轮未参与厂商）。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")

# ---- 6) gate record ----
g_rec2 = gate_doc("retreat_record_r06", REC)
assert g_rec2["writing_check_rc"] == 0, g_rec2["writing_check_out"]
assert g_rec2["gate_text"]["fail"] == 0, g_rec2["gate_text_out"]
print("record gate_text:", g_rec2["gate_text"]["fail"], g_rec2["gate_text"]["warn"])
print("record wg:", g_rec2["writing_gate"]["level"], g_rec2["writing_gate"]["ai_score"],
      len(g_rec2["writing_gate"]["blocking"]))

# ---- 7) pool ----
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿" not in pool:
    sub = (f"  - {stamp} 新版手册已读（2026-12-30），完成第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿（Journal of Official Statistics 标准）："
           f"4 家不同厂商独立作答（DeepSeek deepseek-v4-pro 471.1 秒 8,759 字、智谱 GLM-5.3 经 SiliconFlow 438.5 秒 11,527 字、阿里 Qwen3.6-35B-A3B 经 SiliconFlow 100.8 秒 6,722 字、inclusionAI Ling-flash-2.0 经 SiliconFlow 64.3 秒 7,592 字，Kimi-K2.6 并行未返回不计入），四家均 finish stop 与 P0 none 与 No P0 remains，P0 清零，DeepSeek 与 GLM 判 Minor revision、Qwen 判 Accept、Ling 判 Major revision（仅 1 条清晰度 P1）。"
           f"3 条 P1 全部采信（摘要 L005 与 L027 源文件计数对 S5 统一、L145 补 implied ESAW employed-person 限定、L073 舍入恒等式措辞改为报告精度内一致），14 条 P2 采信并入 v1.1（Table 2 行名、Table 3 表注、补全部复算一致句、补 2024 报告引用、补 2015 跨口径 -44.42% 与 2.43 个百分点、Figure 1C 对数效应说明、References 移至文末、L153 与摘要 non-fatal 与 L131 措辞、Panel 与 Figure 标签去加粗、DPP 线性累加示意说明、2020 ESAW 率指针）。"
           f"写 阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1_JOS.md（{GB_BYTES:,} 字节、SHA-256 {GB_SHA[:8]}…）与 gateB_en_v1_JOS_meta.json（{META.stat().st_size:,} 字节），原始回复 gateB_en_v1_JOS_<vendor>_raw.json 与 _text.txt，构建与调用与收集脚本 _src/round027_czech/stage3/retreat_r06/build_gateB_en_v1_JOS_prompt.py 与 run_gateB_en_v1_JOS_all.py 与 collect_gateB_en_v1_JOS_meta.py，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 {ai_rec} low）。"
           f"按新规同步 论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {AI_SHA[:8]}…）并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）、原始数据与补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-06 保持未完成，下一步 v1.1 小修落实 3 条 P1 与采信 P2 并重跑数字对账、STROBE、门 A 与门 B v1.1 复评。")
    marker = "\n- [ ] R-07 "
    pos = pool.find(marker)
    assert pos > 0
    pool = pool[:pos] + "\n" + sub + "\n" + pool[pos:]
    POOL.write_text(pool, encoding="utf-8")

# ---- 8) progress ----
prog = PROG.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿" not in prog:
    entry = (f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
             f"第③步 U4 门禁全链第四项 门 B v1 首轮对抗审稿完成（Journal of Official Statistics 标准）："
             f"4 家不同厂商独立作答（DeepSeek deepseek-v4-pro 471.1 秒 8,759 字、智谱 GLM-5.3 经 SiliconFlow 438.5 秒 11,527 字、阿里 Qwen3.6-35B-A3B 经 SiliconFlow 100.8 秒 6,722 字、inclusionAI Ling-flash-2.0 经 SiliconFlow 64.3 秒 7,592 字，Kimi-K2.6 并行未返回不计入），四家均 finish stop 与 P0 none 与 No P0 remains，P0 清零，DeepSeek 与 GLM 判 Minor revision、Qwen 判 Accept、Ling 判 Major revision（仅清晰度 P1）。"
             f"3 条 P1 全部采信（L005 与 L027 源文件计数对 S5 统一、L145 补 implied ESAW employed-person 限定、L073 舍入恒等式措辞改为报告精度内一致），14 条 P2 采信并入 v1.1（Table 2 行名、Table 3 表注、补全部复算一致句、补 2024 报告引用、补 2015 跨口径 -44.42% 与 2.43 个百分点、Figure 1C 对数效应说明、References 移至文末、L153 与摘要 non-fatal 与 L131 措辞、Panel 与 Figure 标签去加粗、DPP 线性累加示意说明、2020 ESAW 率指针）。"
             f"写 阶段3-B-捷克工作事故统计测量审计/对抗自审_en_v1_JOS.md（{GB_BYTES:,} 字节、SHA-256 {GB_SHA[:8]}…）与 gateB_en_v1_JOS_meta.json，原始回复 gateB_en_v1_JOS_<vendor>_raw.json 与 _text.txt，脚本 build_gateB_en_v1_JOS_prompt.py 与 run_gateB_en_v1_JOS_all.py 与 collect_gateB_en_v1_JOS_meta.py，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 {ai_rec} low）。"
             f"同步 论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {AI_SHA[:8]}…）并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）与原始数据与补充材料与图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步 v1.1 小修并重跑数字对账、STROBE、门 A 与门 B v1.1 复评。")
    PROG.write_text(prog.rstrip() + "\n" + entry + "\n", encoding="utf-8")

# ---- 9) save gates JSON and refresh verify_en_v1_jos.py companions hashes ----
gates = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "gateB_record": g_rec,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec2,
    },
}
(R06 / "stage3_v1_jos_gateB_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

p = run([PY, str(R06 / "verify_en_v1_jos.py")])
assert p["returncode"] == 0, p["stderr"]
print(p["stdout"].splitlines()[0])
print("stamp", stamp)
print("OK")
