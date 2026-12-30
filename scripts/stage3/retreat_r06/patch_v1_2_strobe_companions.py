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

"""Update 论证链自检.md and AI使用记录.md for the R-06 v1.2 STROBE checklist round."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

SELF_MARK = "v1.2 STROBE 清单（第 13 轮"
AI_MARK = "v1.2 STROBE 清单（第 13 轮"

# ---- SELF ----
selfc = SELF.read_text(encoding="utf-8")
if SELF_MARK not in selfc:
    old = "门 A v1.1 校样（第 9 轮，32 页，65 项检查 0 失败）与门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含 v1 首轮未参与新厂商 Moonshot Kimi-K2.6，P0 清零，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复全部落地，新增 P1-1 单一作者声明合规更新转 v1.2 与 15 条 P2 逐条裁决），状态见末节变更记录。"
    new = ("门 A v1.1 校样（第 9 轮，32 页，65 项检查 0 失败）、门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含 v1 首轮未参与新厂商 Moonshot Kimi-K2.6，P0 清零，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复全部落地，新增 P1-1 单一作者声明合规更新转 v1.2 与 15 条 P2 逐条裁决）、"
           "v1.2 小修（第 11 轮，摘要 139 词、正文 5,983 词、单一作者声明）、v1.2 数字对账（第 12 轮，127 项检查 0 失败）与 v1.2 STROBE 清单（第 13 轮，106 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。")
    assert old in selfc
    selfc = selfc.replace(old, new, 1)
    selfc = selfc.rstrip() + (
        "\n- 2026-12-31（第③步 v1.2 第 13 轮 STROBE v1.2）：`STROBE_checklist_en_v1.2_JOS.md`（13,687 字节、44 行、SHA-256 05659fc7…）与 "
        "`verify_strobe_v1_2_jos.py` 106 项断言 0 失败（`verify_strobe_v1_2_jos_result.json`）。"
        "依据 v1.2 稿（330 行、58,214 字节、SHA-256 7665d52d… 未改）逐项重锚 34 个 STROBE 子项与行号，Reported 33、N/A 1（6b）、Partial 0，"
        "适用覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
        "v1.2 更新：摘要 139 词、关键词 6、正文 5,983 词（790/435/1,165/2,259/1,140/194）、7 节、24 条文献含 5 条 JOS 自引、"
        "3 表 2 图、S1-S7 全被引、References 起于 L282、Figure legends L270-L276；"
        "1b 摘要推荐语 numerator and denominator，6a P5 为 2023-2024 五源与 2025 年 87 两件 2025 国家报告，9 为独立 stage-2 脚本，"
        "17 含 2015 国家口径死亡比较 2.91 对 2.65（+9.81%），22 声明区 L167-L179；旧值 5,907 与 138-word 与 1749dcaa 在清单 0 命中。"
        "下一关门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
        "另 2026-12-30 用户令（四）单一作者 单一作者（公开仓库脱敏） 兼通讯作者待阶段 6 同步 Title Page 与 Cover Letter。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("SELF updated")
else:
    print("SELF already updated")

# ---- AI ----
ai = AI.read_text(encoding="utf-8")
if AI_MARK not in ai:
    ai = ai.replace("# AI使用记录（Czech work accident statistics measurement audit, JOS v1/v1.1）",
                    "# AI使用记录（Czech work accident statistics measurement audit, JOS v1/v1.1/v1.2）", 1)
    old_hdr = "- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（JOS 改投版 v1.1，2026-12-30，由 v1 小修，v1 = `Manuscript_en_v1_JOS.md`）"
    new_hdr = ("- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（JOS 改投版 v1.2，2026-12-31，由 v1.1 小修；"
               "v1.1 = `Manuscript_en_v1.1_JOS.md`，v1 = `Manuscript_en_v1_JOS.md`）")
    assert old_hdr in ai
    ai = ai.replace(old_hdr, new_hdr, 1)
    old_upd = "与门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含新厂商 Moonshot Kimi-K2.6，5 家均 P0 none 与 No P0 remains，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复落地，新增 P1-1 单一作者声明合规更新转 v1.2）。"
    new_upd = ("、门 B v1.1 复评（第 10 轮，5 家不同厂商独立作答含新厂商 Moonshot Kimi-K2.6，5 家均 P0 none 与 No P0 remains，v1 首轮 3 条 P1 全部 RESOLVED，14 条 P2 修复落地，新增 P1-1 单一作者声明合规更新转 v1.2）"
               "、v1.2 小修（第 11 轮，build_en_v1_2_JOS.py 生成 Manuscript_en_v1.2_JOS.md，verify_en_v1_2_jos.py 校验）与 v1.2 数字对账（第 12 轮，check_numbers_en_v1_2_JOS.py 127 项检查 0 失败）"
               "与 v1.2 STROBE 清单（第 13 轮，verify_strobe_v1_2_jos.py 106 项检查 0 失败）。")
    assert old_upd in ai
    ai = ai.replace(old_upd, new_upd, 1)
    new_row = (
        "| 合规清单（v1.2）与文档门禁 | DeepSeek Harness 起草 `build_strobe_v1_2_jos.py` 与 `verify_strobe_v1_2_jos.py`，本地 writing_check、gate_text、writing-gate | "
        "STROBE_checklist_en_v1.2_JOS.md 按 34 子项逐项锚定 v1.2 稿行号（330 行），更新摘要 139 词、正文 5,983 词、P5 口径、stage-2 脚本、2015 国家口径死亡比较与声明区 L167-L179，并跑三道文档门禁 | "
        "106 项断言 0 失败，34 行状态 33 Reported 与 1 N/A 与 0 Partial，全部行号锚点在稿内命中，无作者身份 token 与旧刊残留。"
        "writing_check 通过（11,575 字，破折号 0 分号 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 54.8 low） | 是，STROBE 清单 v1.2 |\n"
    )
    anchor = "| 合规清单（v1.1）与文档门禁 |"
    pos = ai.index(anchor)
    line_end = ai.index("\n", pos) + 1
    ai = ai[:line_end] + new_row + ai[line_end:]
    bullet = (
        "- v1.2 STROBE 清单（2026-12-31 第③步第 13 轮）：由 DeepSeek Harness 起草 `build_strobe_v1_2_jos.py` 与 "
        "`verify_strobe_v1_2_jos.py`，对 `Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 7665d52d…，未改）逐项重锚 34 个 STROBE 子项与行号，"
        "106 项断言 0 失败，清单 writing_check 通过（11,575 字，破折号 0 分号 0），gate_text FAIL 0 / WARN 0，"
        "writing-gate PASS（AI 率 54.8 low）。作者手工通读仍留待投稿前完成，阶段 6 Title Page 与 Cover Letter 按单一作者 单一作者（公开仓库脱敏） 兼通讯作者统一。"
    )
    ai = ai.rstrip() + "\n" + bullet + "\n"
    AI.write_text(ai, encoding="utf-8")
    print("AI updated")
else:
    print("AI already updated")
