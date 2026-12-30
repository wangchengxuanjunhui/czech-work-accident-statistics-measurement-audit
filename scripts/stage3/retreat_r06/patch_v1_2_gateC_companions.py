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

"""Update 论证链自检.md and AI使用记录.md for the R-06 v1.2 Gate C round."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

# ---- SELF ----
selfc = SELF.read_text(encoding="utf-8")
if "门 C 机械检查、writing-gate 与质量门禁（第 16 轮" not in selfc:
    old_tail = "与 v1.2 STROBE 清单（第 13 轮，106 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。"
    new_tail = ("、v1.2 STROBE 清单（第 13 轮，106 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）、"
                "门 A v1.2 校样（第 14 轮，31 页，65 项检查 0 失败）、"
                "门 B v1.2 复核（第 15 轮，5 家不同厂商独立作答，P0 清零，无成立必改项）、"
                "门 C 机械检查、writing-gate 与质量门禁（第 16 轮，12 件 FAIL 0，交付与记录层 8 件 PASS，writing_check 11 件通过，paper_quality_gate 100/100），"
                "状态见末节变更记录。")
    assert old_tail in selfc, "self tail not found"
    selfc = selfc.replace(old_tail, new_tail, 1)
    selfc = selfc.rstrip() + (
        "\n- 2026-12-31（第③步 v1.2 第 16 轮门 C 与质量门禁）：`门C_机械检查记录_en_v1.2_JOS_2026-12-31.md`，"
        "gate_text 12 件均 FAIL 0（11 件 WARN 0，退稿处理记录 WARN 1 为内部记录历史引述），"
        "writing-gate 交付与记录层 8 件 PASS 且无阻断项，4 件内部工作记录阻断项均为 process_residue 按用途豁免，"
        "writing_check 11 件 Markdown 通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（2026-12-31 01:14）。"
        "结构复核 330 行、LF 字符 57,962、磁盘字节 58,214，摘要 139 词，关键词 6，正文 5,983 词（790/435/1,165/2,259/1,140/194），"
        "24 条文献含 5 条 JOS 自引且按首现 1 至 24 全被引，3 表 2 图，S1 至 S7 全被引，匿名主稿身份 token 0 命中。"
        "稿件 7665d52d… 未改，数字对账 v1.2 127 项 0 失败，STROBE v1.2 33/34 = 97.1%，门 A v1.2 65 项 0 失败，门 B v1.2 5 家 P0 清零，"
        "verify_en_v1_2_jos.py 522 项 0 失败。下一步公开仓库同步 v1.2 材料并做匿名回读一致核验，随后阶段 6 投稿材料与终检。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("SELF updated")
else:
    print("SELF already updated")

# ---- AI ----
ai = AI.read_text(encoding="utf-8")
if "门 C 机械检查、writing-gate 与质量门禁（v1.2）" not in ai:
    old_tail = "新增 P1 1 条不成立与 12 条 P2 逐条裁决，无成立必改项）。"
    new_tail = ("新增 P1 1 条不成立与 12 条 P2 逐条裁决，无成立必改项）、"
                "门 C 机械检查、writing-gate 与质量门禁（第 16 轮，12 件 FAIL 0，writing-gate 交付与记录层 8 件 PASS，writing_check 11 件通过，paper_quality_gate 100/100）。")
    assert old_tail in ai, "ai line5 tail not found"
    ai = ai.replace(old_tail, new_tail, 1)
    anchor = "| 对抗审稿（v1.2 复核） |"
    pos = ai.index(anchor)
    end = ai.index("\n", pos) + 1
    new_row = (
        "| 门 C 机械检查、writing-gate 与质量门禁（v1.2） | DeepSeek Harness 起草 `run_gateC_v1_2_JOS.py` 与 `check_gateC_en_v1_2_JOS.py`，本地 gate_text、writing-gate、writing_check 与 paper_quality_gate | "
        "对 v1.2 稿与 11 件配套及记录共 12 件跑 gate_text 与 writing-gate，11 件 Markdown 跑 writing_check，对阶段 3 目录跑 paper_quality_gate，产出 `门C_机械检查记录_en_v1.2_JOS_2026-12-31.md` | "
        "gate_text 12 件 FAIL 0（11 件 WARN 0，退稿处理记录 WARN 1 为内部记录历史引述），writing-gate 交付与记录层 8 件 PASS 无阻断项，4 件内部记录阻断项均为 process_residue 按用途豁免，"
        "writing_check 11 件通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100。结构 330 行、LF 57,962 字符、58,214 字节、摘要 139 词、关键词 6、正文 5,983 词、24 条文献含 5 条 JOS 自引、3 表 2 图、S1 至 S7 全被引 | "
        "是（门 C 机械检查记录，进阶段 6 检查记录） |\n"
    )
    ai = ai[:end] + new_row + ai[end:]
    bullet = (
        "- v1.2 门 C 机械检查、writing-gate 与质量门禁（2026-12-31 第③步第 16 轮）：由 DeepSeek Harness 起草 `run_gateC_v1_2_JOS.py` 与 `check_gateC_en_v1_2_JOS.py`，"
        "对 `Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 7665d52d…，未改）与 11 件配套及记录跑四道门，"
        "gate_text 12 件 FAIL 0，writing-gate 交付与记录层 8 件 PASS 且无阻断项，writing_check 11 件通过，paper_quality_gate PASS 100/100，记录 `门C_机械检查记录_en_v1.2_JOS_2026-12-31.md`。"
        "作者手工通读仍留待阶段 6 完成，阶段 6 Title Page 与 Cover Letter 按单一作者 单一作者（公开仓库脱敏） 兼通讯作者统一。"
    )
    ai = ai.rstrip() + "\n" + bullet + "\n"
    AI.write_text(ai, encoding="utf-8")
    print("AI updated")
else:
    print("AI already updated")
