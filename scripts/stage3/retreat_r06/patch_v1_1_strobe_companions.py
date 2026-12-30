# -*- coding: utf-8 -*-
"""Update 论证链自检.md and AI使用记录.md for the R-06 v1.1 STROBE checklist round."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

# ---- SELF ----
selfc = SELF.read_text(encoding="utf-8")
if "v1.1 STROBE 清单（第 8 轮" not in selfc:
    old = "v1.1 数字对账（第 7 轮，116 项检查 0 失败），状态见末节变更记录。"
    new = "v1.1 数字对账（第 7 轮，116 项检查 0 失败）、v1.1 STROBE 清单（第 8 轮，76 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。"
    assert old in selfc
    selfc = selfc.replace(old, new)
    selfc = selfc.rstrip() + (
        "\n- 2026-12-30（第③步 v1.1 第 8 轮 STROBE v1.1）：`STROBE_checklist_en_v1.1_JOS.md` 与 "
        "`verify_strobe_v1_1_jos.py` 76 项断言 0 失败（`verify_strobe_v1_1_jos_result.json`）。"
        "依据 v1.1 稿（330 行、SHA-256 1749dcaa… 未改）更新 34 子项行号与内容，Reported 33、N/A 1（6b）、Partial 0，"
        "适用覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%。"
        "更正源文件构成计数为 13 件官方文件（10 件国家文件加 3 件 Eurostat ESAW 提取）加 2 套 Eurostat 基准提取共 15 件冻结来源。"
        "结构复核：摘要 138 词、关键词 6、正文 5,907 词（790/435/1,148/2,214/1,126/194）、7 节、24 条文献含 5 条 JOS 自引、"
        "3 表 2 图、S1-S7 全被引、References 起于 L282、Figure legends L270-L276。"
        "下一关门 A v1.1 逐页校样与目检、门 B v1.1 复评。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("SELF updated")
else:
    print("SELF already updated")

# ---- AI ----
ai = AI.read_text(encoding="utf-8")
if "v1.1 STROBE 清单（第 8 轮" not in ai:
    old = "与 v1.1 数字对账（第 7 轮，check_numbers_en_v1_1_JOS.py 116 项检查 0 失败）。"
    new = "与 v1.1 数字对账（第 7 轮，check_numbers_en_v1_1_JOS.py 116 项检查 0 失败）与 v1.1 STROBE 清单（第 8 轮，verify_strobe_v1_1_jos.py 76 项检查 0 失败）。"
    assert old in ai
    ai = ai.replace(old, new, 1)
    new_row = (
        "| 合规清单（v1.1）与文档门禁 | DeepSeek Harness 起草 `build_strobe_v1_1_jos.py` 与 `verify_strobe_v1_1_jos.py`，本地 writing_check、gate_text、writing-gate | "
        "STROBE_checklist_en_v1.1_JOS.md 按 34 子项逐项锚定 v1.1 稿行号（330 行），更新摘要 138 词、正文 5,907 词、表述与源文件构成计数（13 件官方文件加 2 套 Eurostat 基准提取），并跑三道文档门禁 | "
        "76 项断言 0 失败，34 行状态 33 Reported 与 1 N/A 与 0 Partial，全部行号锚点在稿内命中，无作者身份 token 与旧刊残留。"
        "writing_check 通过（11,306 字，破折号 0 分号 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 54.8 low） | 是，STROBE 清单 v1.1 |\n"
    )
    anchor = "| 门 A 校样与逐页目检 |"
    pos = ai.index(anchor)
    ai = ai[:pos] + new_row + ai[pos:]
    bullet = (
        "- v1.1 STROBE 清单（2026-12-30 第③步第 8 轮）：由 DeepSeek Harness 起草 `build_strobe_v1_1_jos.py` 与 "
        "`verify_strobe_v1_1_jos.py`，对 `Manuscript_en_v1.1_JOS.md`（SHA-256 1749dcaa…，未改）逐项重锚 34 个 STROBE 子项，"
        "76 项断言 0 失败；清单 writing_check 通过（11,306 字，破折号 0 分号 0），gate_text FAIL 0 / WARN 0，"
        "writing-gate PASS（AI 率 54.8 low）。作者手工通读仍留待投稿前完成。"
    )
    ai = ai.rstrip() + "\n" + bullet + "\n"
    AI.write_text(ai, encoding="utf-8")
    print("AI updated")
else:
    print("AI already updated")
