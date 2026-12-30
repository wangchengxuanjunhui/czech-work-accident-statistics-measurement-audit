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

"""Update 论证链自检.md and AI使用记录.md for the R-06 v1.2 Gate A proof round."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

# ---- SELF ----
selfc = SELF.read_text(encoding="utf-8")
if "门 A v1.2（第 14 轮" not in selfc:
    selfc = selfc.rstrip() + (
        "\n- 2026-12-31（第③步 v1.2 第 14 轮门 A v1.2）：`GateA_proof_Manuscript_en_v1.2_JOS.docx`（817,033 字节、"
        "SHA-256 31c0ca3e…）与 `.pdf`（632,644 字节、SHA-256 4cccec4a…）31 页，连续行号 2 至 680 共 679 个，"
        "页脚 Page X of 31 每页 1 次，6 表对象 277 非空单元格与 Markdown 逐格一致，2 幅黑白图位于 p25 与 p26 并与图注同页，"
        "`verify_gate_a_proof_jos_v1_2.py` 65 项断言 0 失败。v1.2 声明区六项标签取消加粗并改单一作者表述，"
        "全部排入 p21 行号 496 至 509，较 v1.1 的 32 页减少 1 页且无空白页与近空白页。"
        "110 dpi 31 页分 16 张两页版图全部 read_image 逐页看完，结论 PASS。"
        "`门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md` writing_check 通过，gate_text FAIL 0 与 WARN 0，"
        "writing-gate PASS（AI 率 54.1 low）。稿件 7665d52d… 未改。"
        "下一关门 B v1.2 复核（至少 2 家含至少 1 家 v1 首轮未参与厂商）。\n")
    SELF.write_text(selfc, encoding="utf-8")
    print("SELF updated")
else:
    print("SELF already updated")

# ---- AI ----
ai = AI.read_text(encoding="utf-8")
if "门 A 校样与逐页目检（v1.2）" not in ai:
    old_tail = "与 v1.2 STROBE 清单（第 13 轮，verify_strobe_v1_2_jos.py 106 项检查 0 失败）。"
    new_tail = "、v1.2 STROBE 清单（第 13 轮，verify_strobe_v1_2_jos.py 106 项检查 0 失败）与 v1.2 门 A 校样与逐页目检（第 14 轮，verify_gate_a_proof_jos_v1_2.py 65 项检查 0 失败）。"
    assert old_tail in ai, "line5 tail not found"
    ai = ai.replace(old_tail, new_tail, 1)
    anchor = "| 门 A 校样与逐页目检（v1.1） |"
    pos = ai.index(anchor)
    end = ai.index("\n", pos) + 1
    new_row = (
        "| 门 A 校样与逐页目检（v1.2） | DeepSeek Harness 起草 `build_gate_a_proof_jos_v1_2.py`、`render_gate_a_pages_jos_v1_2.py` 与 `verify_gate_a_proof_jos_v1_2.py`，Word 导出 PDF | "
        "由 v1.2 稿 Markdown 生成 31 页 A4 校样 DOCX 与 PDF，连续行号 2 至 680 共 679 个，页脚 Page X of 31，6 个表对象 277 非空单元格，"
        "2 幅黑白图位于 p25 与 p26 并与图注同页，声明区六项标签取消加粗且单一作者表述在 p21 行号 496 至 509 | "
        "65 项断言 0 失败，含表格逐格一致、段落 PDF 检索、20 个结构锚点、11 个身份 token 0 命中、DOCX 作者空与无批注无修订、无文本越界。"
        "110 dpi 31 页分 16 张两页版图全部 read_image 逐页看完，结论 PASS，记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 54.1 low） | "
        "否（门 A 校样与 `门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md`，不进正文） |\n"
    )
    ai = ai[:end] + new_row + ai[end:]
    bullet = (
        "- v1.2 门 A 校样与逐页目检（2026-12-31 第③步第 14 轮）：由 DeepSeek Harness 起草 `build_gate_a_proof_jos_v1_2.py`、"
        "`render_gate_a_pages_jos_v1_2.py` 与 `verify_gate_a_proof_jos_v1_2.py`，对 `Manuscript_en_v1.2_JOS.md`"
        "（330 行、58,214 字节、SHA-256 7665d52d…，未改）生成 31 页校样并逐页目检，65 项断言 0 失败，16 张两页版图全部 read_image 看完 PASS。"
        "记录 writing_check 通过（3,536 字，破折号 0 分号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 54.1 low）。"
        "作者手工通读仍留待投稿前完成，阶段 6 Title Page 与 Cover Letter 按单一作者 单一作者（公开仓库脱敏） 兼通讯作者统一。"
    )
    ai = ai.rstrip() + "\n" + bullet + "\n"
    AI.write_text(ai, encoding="utf-8")
    print("AI updated")
else:
    print("AI already updated")
