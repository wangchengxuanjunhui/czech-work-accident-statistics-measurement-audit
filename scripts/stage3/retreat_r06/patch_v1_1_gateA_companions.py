# -*- coding: utf-8 -*-
"""Update 论证链自检.md and AI使用记录.md for the R-06 v1.1 Gate A proof round."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

# ---- SELF ----
selfc = SELF.read_text(encoding="utf-8")
if "门 A v1.1（第 9 轮" not in selfc:
    old = "下一关门 A v1.1 逐页校样与目检、门 B v1.1 复评。"
    new = "下一关门 A v1.1 逐页校样与目检、门 B v1.1 复评。"
    assert old in selfc
    selfc = selfc.rstrip() + (
        "\n- 2026-12-30（第③步 v1.1 第 9 轮门 A v1.1）：`GateA_proof_Manuscript_en_v1.1_JOS.docx`（816,986 字节、"
        "SHA-256 2cf2dd5a…）与 `.pdf`（635,154 字节、SHA-256 cafe1f7e…）32 页，连续行号 2 至 677 共 676 个，"
        "页脚 Page X of 32 每页 1 次，6 表对象 277 非空单元格与 Markdown 逐格一致，2 幅黑白图位于 p26 与 p27 并与图注同页，"
        "`verify_gate_a_proof_jos_v1_1.py` 65 项断言 0 失败。首版 34 页出现 p26 与 p28 两个近空白页，改段前分页后重建降至 32 页。"
        "110 dpi 32 页分 16 张两页版图全部 read_image 逐页看完，结论 PASS。"
        "`门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md` writing_check 通过，gate_text FAIL 0 与 WARN 0，"
        "writing-gate PASS（AI 率 56.5 low）。稿件 1749dcaa… 未改。下一关门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商）。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("SELF updated")
else:
    print("SELF already updated")

# ---- AI ----
ai = AI.read_text(encoding="utf-8")
if "门 A v1.1（第 9 轮" not in ai:
    anchor = "| 门 A 校样与逐页目检 |"
    pos = ai.index(anchor)
    new_row = (
        "| 门 A 校样与逐页目检（v1.1） | DeepSeek Harness 起草 `build_gate_a_proof_jos_v1_1.py`、`render_gate_a_pages_jos_v1_1.py` 与 `verify_gate_a_proof_jos_v1_1.py`，Word 导出 PDF | "
        "由 v1.1 稿 Markdown 生成 32 页 A4 校样 DOCX 与 PDF，连续行号 2 至 677 共 676 个，页脚 Page X of 32，6 个表对象 277 非空单元格，"
        "2 幅黑白图位于 p26 与 p27 并与图注同页，首版 34 页的 2 个近空白页改为段前分页后消除 | "
        "65 项断言 0 失败，含表格逐格一致、段落 PDF 检索、20 个结构锚点、11 个身份 token 0 命中、DOCX 作者空与无批注无修订、无文本越界。"
        "110 dpi 32 页分 16 张两页版图全部 read_image 逐页看完，结论 PASS，记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 56.5 low） | "
        "否（门 A 校样与 `门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md`，不进正文） |\n"
    )
    ai = ai[:pos] + new_row + ai[pos:]
    bullet = (
        "- v1.1 门 A 校样与逐页目检（2026-12-30 第③步第 9 轮）：由 DeepSeek Harness 起草 `build_gate_a_proof_jos_v1_1.py`、"
        "`render_gate_a_pages_jos_v1_1.py` 与 `verify_gate_a_proof_jos_v1_1.py`，对 `Manuscript_en_v1.1_JOS.md`（SHA-256 1749dcaa…，未改）"
        "生成 32 页校样并逐页目检，65 项断言 0 失败，16 张两页版图全部 read_image 看完 PASS。"
        "记录 writing_check 通过（3,261 字，破折号 0 分号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 56.5 low）。"
        "作者手工通读仍留待投稿前完成。"
    )
    ai = ai.rstrip() + "\n" + bullet + "\n"
    AI.write_text(ai, encoding="utf-8")
    print("AI updated")
else:
    print("AI already updated")
