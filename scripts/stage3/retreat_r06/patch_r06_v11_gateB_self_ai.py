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

"""Update 论证链自检.md and AI使用记录.md for the R-06 step 3 v1.1 Gate B re-review."""
import hashlib
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- 论证链自检.md ----
s = SELF.read_text(encoding="utf-8")
old_upd = "v1.1 STROBE 清单（第 8 轮，76 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。"
new_upd = "v1.1 STROBE 清单（第 8 轮，76 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）、门 A v1.1 校样（第 9 轮，32 页，65 项检查 0 失败）与门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含 v1 首轮未参与新厂商 Moonshot Kimi-K2.6，P0 清零，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复全部落地，新增 P1-1 单一作者声明合规更新转 v1.2 与 15 条 P2 逐条裁决），状态见末节变更记录。"
if "第 10 轮门 B v1.1 复评" not in s:
    assert old_upd in s
    s = s.replace(old_upd, new_upd)
    s = s.rstrip() + (
        "\n- 2026-12-31（第③步 v1.1 第 10 轮门 B v1.1 复评）：5 家不同厂商独立作答（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、Moonshot Kimi-K2.6 非思考模式为 v1 首轮未参与新厂商、阿里 Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0），5 家均 P0 none 与 No P0 remains，P0 清零。DeepSeek 与 GLM 判 Minor revision，Kimi 与 Qwen 与 Ling 判 Accept。v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复全部落地且未引入新错误。新增 P1 两条：P1-1（GLM、DeepSeek、Kimi 同点）L177 与 L179 作者声明仍为双角色表述，按 2026-12-30 用户令（四）单一作者 单一作者（公开仓库脱敏） 兼通讯作者须在 v1.2 与 Title Page 与 Cover Letter 落实。P1-2（GLM）L085 的 60 项检查被判不成立，指阶段 2 独立复核脚本 60 项检查，与第 7 轮 116 项数字对账是不同脚本。新增 15 条 P2 中 10 条采信、3 条部分采信、2 条不成立（L139 区间 1.27 经精确 Poisson 下限 1.2748 复算正确，Table 1 列头无误）。写 `对抗自审_en_v1.1_JOS.md`，记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 52.8 low）。稿件 1749dcaa… 未改。下一步 v1.2 小修落实单一作者声明与采信 P2 并重跑 verify、数字对账、STROBE、门 A 与门 B 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。\n"
    )
    SELF.write_text(s, encoding="utf-8", newline="\n")
    print("self-check updated")

# ---- AI使用记录.md ----
a = AI.read_text(encoding="utf-8")
old_ai = "v1.1 STROBE 清单（第 8 轮，verify_strobe_v1_1_jos.py 76 项检查 0 失败）。"
new_ai = "v1.1 STROBE 清单（第 8 轮，verify_strobe_v1_1_jos.py 76 项检查 0 失败）、门 A v1.1 校样（第 9 轮，verify_gate_a_proof_jos_v1_1.py 65 项检查 0 失败）与门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含新厂商 Moonshot Kimi-K2.6，5 家均 P0 none 与 No P0 remains，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复落地，新增 P1-1 单一作者声明合规更新转 v1.2）。"
if "第 10 轮，5 家不同厂商独立作答" not in a:
    assert old_ai in a
    a = a.replace(old_ai, new_ai)
    row_anchor = "| 对外部 AI 段落的独立复核 |"
    new_rows = (
        "| 对抗审稿（v1.1 复评） | JOS v1.1 门 B 复评：DeepSeek deepseek-v4-pro（主对抗兼验证）、智谱 GLM-5.3 经 SiliconFlow（验证兼对抗）、Moonshot Kimi-K2.6 经 SiliconFlow `enable_thinking=false`（独立对抗，v1 首轮未参与新厂商）、阿里 Qwen3.6-35B-A3B 经 SiliconFlow（独立对抗）、inclusionAI Ling-flash-2.0 经 SiliconFlow（快速独立验证） | "
        "全文 v1.1 稿逐行加 L### 行号，含 JOS 背景与硬项、研究摘要、v1 首轮问题与 v1.1 修复清单、关键数值、v1.1 门禁证据与复评指令，五家独立调用互不引用，原始回复与元数据 gateB_en_v1_1_JOS_<vendor>_raw.json 与 gateB_en_v1_1_JOS_meta.json（Kimi 为 gateB_en_v1_1_JOS_kimi_nothink_raw.json） | "
        "五家均 finish stop 且 P0 none 与 No P0 remains，P0 清零。v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复落地。DeepSeek 与 GLM 判 Minor revision，Kimi 与 Qwen 与 Ling 判 Accept。新增 P1-1 采信转 v1.2（单一作者声明），P1-2 不成立（L085 的 60 项检查为阶段 2 独立复核脚本），15 条 P2 逐条裁决见 对抗自审_en_v1.1_JOS.md | 是（门 B 复评记录，进投稿前检查记录） |\n"
        "| 对外部 AI 段落的独立复核（v1.1 复评） | JOS v1.1 门 B 复评五家不同厂商独立作答（DeepSeek、智谱 GLM-5.3、Moonshot Kimi-K2.6、阿里 Qwen3.6、inclusionAI Ling） | 全文 v1.1 稿送审，重点核 v1 首轮 P1 与 P2 修复是否落地，主张与证据、数字复算、结论强度与 JOS scope 与硬项 | 五家均 No P0 remains，scope clear fit，数字复算一致，v1 首轮 P1 全部 RESOLVED，无新 P0。新增 P1-1 单一作者声明合规与采信 P2 转 v1.2。作者逐段通读仍待阶段 6 完成 | 是（门 B 复评记录） |\n"
    )
    if "| 对抗审稿（v1.1 复评） |" not in a:
        assert row_anchor in a
        # insert the two rows before the 对外部 AI 段落的独立复核 row
        pos = a.find(row_anchor)
        a = a[:pos] + new_rows + a[pos:]
    # 披露声明 responsibilities note
    old_tail = "门 B v1.1 复评 P0 清零后方可提交。"
    new_tail = "门 B v1.1 复评 P0 清零已达成（5 家不同厂商独立作答，含 v1 首轮未参与新厂商 Moonshot Kimi-K2.6），作者（作者（公开仓库脱敏））逐段手工通读仍待阶段 6 完成，声明区按 2026-12-30 用户令（四）改为单一作者 单一作者（公开仓库脱敏） 兼通讯作者须在 v1.2 落实。"
    if old_tail in a:
        a = a.replace(old_tail, new_tail)
    a = a.rstrip() + (
        "\n- v1.1 门 B 复评（2026-12-31 第③步第 10 轮）：由 DeepSeek Harness 起草 build_gateB_en_v1_1_JOS_prompt.py、run_gateB_en_v1_1_JOS_all.py、run_gateB_vendor_nothink.py 与 collect_gateB_en_v1_1_JOS_meta.py，对 Manuscript_en_v1.1_JOS.md（SHA-256 1749dcaa… 未改）组织 5 家不同厂商独立复评（DeepSeek、智谱 GLM-5.3、Moonshot Kimi-K2.6 非思考模式、阿里 Qwen3.6、inclusionAI Ling），五家均 finish stop 且 P0 none 与 No P0 remains，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复落地，逐条裁决见 对抗自审_en_v1.1_JOS.md。该记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 52.8 low）。作者手工通读仍留待阶段 6 完成。\n"
    )
    AI.write_text(a, encoding="utf-8", newline="\n")
    print("ai record updated")

print("self bytes", SELF.stat().st_size, "sha", sha(SELF))
print("ai bytes", AI.stat().st_size, "sha", sha(AI))
