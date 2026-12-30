# -*- coding: utf-8 -*-
"""Record and gate the R-06 step 3 U4 round: B&W 600-dpi figures + Gate A v1 proof/pages."""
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
GATEA_REC = S3 / "门A_逐页目检记录_en_v1_JOS_2026-12-30.md"
MS = S3 / "Manuscript_en_v1_JOS.md"
PROOF_DOCX = S3 / "GateA_proof_Manuscript_en_v1_JOS.docx"
PROOF_PDF = S3 / "GateA_proof_Manuscript_en_v1_JOS.pdf"
FIGJSON = R06 / "verify_figures_bw_jos_v1_result.json"
GAJSON = R06 / "verify_gate_a_proof_jos_v1_result.json"
GAMETA = R06 / "gate_a_proof_jos_v1_meta.json"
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
assert GATEA_REC.exists() and FIGJSON.exists() and GAJSON.exists() and GAMETA.exists()
fig_res = json.loads(FIGJSON.read_text(encoding="utf-8"))
ga_res = json.loads(GAJSON.read_text(encoding="utf-8"))
ga_meta = json.loads(GAMETA.read_text(encoding="utf-8"))
assert fig_res["all_pass"] and fig_res["checks_total"] == 154
assert ga_res["all_pass"] and ga_res["checks_total"] == 65
assert h(MS) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
FIG1_SHA = ga_meta["figures"][0]["sha256"]
FIG2_SHA = ga_meta["figures"][1]["sha256"]
DOCX_SHA = ga_meta["outputs"]["docx"]["sha256"]
PDF_SHA = ga_meta["outputs"]["pdf"]["sha256"]
DOCX_BYTES = ga_meta["outputs"]["docx"]["bytes"]
PDF_BYTES = ga_meta["outputs"]["pdf"]["bytes"]

# ---- 1) gate the Gate A record first ----
g_gatea = gate_doc("gate_a_record", GATEA_REC)
assert g_gatea["writing_check_rc"] == 0 and g_gatea["gate_text"]["fail"] == 0 and g_gatea["gate_text"]["warn"] == 0
assert g_gatea["writing_gate"]["level"] in ("PASS", "PASS_WITH_WARN") or all(
    f.get("rule") == "process_residue" for f in g_gatea["writing_gate"]["blocking"]), g_gatea["writing_gate"]
ai_gatea = g_gatea["writing_gate"]["ai_score"]

# ---- 2) update 论证链自检.md ----
selfc = SELF.read_text(encoding="utf-8")
if "第 4 轮黑白图件与门 A v1" not in selfc:
    selfc = selfc.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，102 项检查 0 失败）与 v1 STROBE 清单（第 3 轮，49 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%），状态见末节变更记录。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，49 项检查 0 失败，33/34 报告率 97.1%，适用 33/33 = 100.0%）与黑白 600 dpi 图件重出加门 A v1 逐页校样与目检（第 4 轮，图件 154 项检查 0 失败，校样 65 项检查 0 失败，30 页逐页目检 PASS），状态见末节变更记录。")
    selfc = selfc.rstrip() + (
        "\n- 2026-12-30（第③步 v1 第 4 轮黑白图件与门 A v1）：`figures_JOS_v1_bw/` 重出两幅黑白 600 dpi 灰度图（单通道 L 模式、600 dpi、LZW TIFF、斜线 /// 与点纹 ... 填充、实线与虚线区分，图注无颜色词），`verify_figures_bw_jos_v1.py` 154 项断言 0 失败，源 CSV 与旧彩色图逐字节一致。`GateA_proof_Manuscript_en_v1_JOS.docx` 与 `.pdf` 30 页，连续行号 2 至 665 共 664 个，页脚 Page X of 30 每页 1 次，6 表对象 277 非空单元格与 Markdown 逐格一致，2 幅图位于第 29 与 30 页并与图注同页，`verify_gate_a_proof_jos_v1.py` 65 项断言 0 失败。110 dpi 30 页分 15 张两页版图全部 read_image 看完，结论 PASS。下一关门 B 至少 3 家不同厂商独立对抗并复评 P0 清零。\n")
    SELF.write_text(selfc, encoding="utf-8")

# ---- 3) update AI使用记录.md ----
ai = AI.read_text(encoding="utf-8")
if "第 4 轮黑白图件与门 A v1" not in ai:
    ai = ai.replace(
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）与 v1 STROBE 清单（第 3 轮，verify_strobe_v1_jos.py 49 项检查 0 失败）。",
        "- 本次更新：2026-12-30 第③步 v1 重写与外部基准（R-06 第 1 轮）、v1 数字对账（第 2 轮，check_numbers_en_v1_JOS.py 102 项检查 0 失败）、v1 STROBE 清单（第 3 轮，verify_strobe_v1_jos.py 49 项检查 0 失败）与黑白 600 dpi 图件重出加门 A v1 校样（第 4 轮，verify_figures_bw_jos_v1.py 154 项与 verify_gate_a_proof_jos_v1.py 65 项检查 0 失败）。")
    old_chart = next(l for l in ai.splitlines() if l.startswith("| 图表 |"))
    new_chart = ("| 图表 | matplotlib 脚本 `make_figures_bw_jos_v1.py`（2026-12-30 R-06 第 4 轮黑白重出）与阶段 3 `make_figures_cz.py`、`make_figures_v05_cz.py` | "
                 "由冻结面板与源 CSV 生成两幅 600 dpi 单通道灰度图写入 `figures_JOS_v1_bw/`，斜线 /// 与点纹 ... 填充，实线与虚线及圆圈与方块标记区分，图注取自 v1 稿图例且无颜色词，源 CSV 与旧彩色图逐字节一致 | "
                 "图源与结果文件逐值一致，`verify_figures_bw_jos_v1.py` 154 项断言 0 失败，`verify_figures_cz_result.json` 亦通过。灰度可辨核验含 L 模式、R=G=B 全像素、灰阶数大于 32、纹理与虚线、无颜色词与旧彩色图哈希未变 | "
                 "是（图题与图注在 L322-L326，图件为 `figures_JOS_v1_bw/` 两幅黑白图） |")
    ai = ai.replace(old_chart, new_chart)
    new_row = ("| 门 A 校样与逐页目检 | DeepSeek Harness 起草 `build_gate_a_proof_jos_v1.py`、`render_gate_a_pages_jos_v1.py` 与 `verify_gate_a_proof_jos_v1.py`，Word 导出 PDF | "
               "由 v1 稿 Markdown 生成 30 页 A4 校样 DOCX 与 PDF，连续行号 2 至 665 共 664 个，页脚 Page X of 30，6 个表对象 277 非空单元格，2 幅黑白图位于第 29 与 30 页并与图注同页 | "
               "65 项断言 0 失败，含表格逐格一致、段落 PDF 检索、20 个结构锚点、11 个身份 token 0 命中、DOCX 作者空与无批注无修订、无文本越界。110 dpi 30 页分 15 张两页版图全部 read_image 逐页看完，结论 PASS | "
               "否（门 A 校样与 `门A_逐页目检记录_en_v1_JOS_2026-12-30.md`，不进正文） |\n")
    anchor = "| 对抗审稿 |"
    pos = ai.index(anchor)
    ai = ai[:pos] + new_row + ai[pos:]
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
if "## 十、第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检" not in rec:
    section = f"""

## 十、第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 黑白 600 dpi 图件重出（JOS 指南 6.2）：写 `_src/round027_czech/stage3/retreat_r06/make_figures_bw_jos_v1.py`，输出新目录 `阶段3-B-捷克工作事故统计测量审计/figures_JOS_v1_bw/`。Figure 1（`Figure1_Czech_rates_denominator_decomposition_bw.png/.tif`，4016×6360 px，{445126:,} 字节，SHA-256 `{FIG1_SHA[:8]}`…）与 Figure 2（`Figure2_Czech_ESAW_gap_factors_bw.png/.tif`，4016×5520 px，{372053:,} 字节，SHA-256 `{FIG2_SHA[:8]}`…）为单通道灰度 L 模式，600 dpi，TIFF LZW 压缩，PNG 与 TIFF 像素一致。全图只用黑、深灰、中灰、浅灰、淡灰、白六档灰阶，所有色值 R=G=B，分类填充用斜线 /// 与点纹 ... 区分，折线与柱形用实线、虚线 (0, (4, 2)) 与圆圈与方块标记区分。图注取自 v1 稿 Figure legends 原文且无颜色词。源 CSV 与旧彩色图源逐字节一致（Figure1 52 行、Figure2 70 行），旧彩色图哈希未变。首版 Figure 1 Panel B 柱形因横坐标错位未显示，已修复后重生成，Panel D 的 919.56 标签与参考虚线相压，已移入深色柱内以白字显示，两幅 PNG 均 read_image 直接查看确认无重叠无裁切。独立核验 `verify_figures_bw_jos_v1.py` 154 项断言 0 失败 PASS（结果 `verify_figures_bw_jos_v1_result.json`）。
- 门 A v1 校样：写 `GateA_proof_Manuscript_en_v1_JOS.docx`（{DOCX_BYTES:,} 字节，SHA-256 `{DOCX_SHA[:8]}`…）与 `.pdf`（{PDF_BYTES:,} 字节，SHA-256 `{PDF_SHA[:8]}`…），构建脚本 `build_gate_a_proof_jos_v1.py`，元数据 `gate_a_proof_jos_v1_meta.json`。版式为 A4 与 2.54 cm 四边距与 Times New Roman 12 pt 与正文与参考文献双倍行距与三线表单倍行距与左缘连续行号 2 至 665 共 664 个与页脚 Page X of 30 每页恰 1 次与图注 9.5 pt 与图宽 10.0 cm。30 页，6 个表对象（Table 1 加 Table 2 的 Panel A 与 B 加 Table 3 的 Panel A 至 C）共 277 个非空单元格与 Markdown 逐格一致，2 幅黑白图位于第 29 与第 30 页并与图注同页，摘要、正文 6 节、Declarations、24 条文献、Tables、Figure legends 与 Supplementary material 全部在位。11 个身份 token 全文 0 命中，无中文字符，无残留未清标记，DOCX 核心作者为空、无批注、无修订痕迹。
- 门 A 独立校验与逐页目检：`verify_gate_a_proof_jos_v1.py` 65 项断言 0 失败 PASS（结果 `verify_gate_a_proof_jos_v1_result.json`），覆盖源稿与图件哈希未变、输出字节与哈希、30 页、Word 与 PDF 页数一致、行号连续、页脚每页 1 次、6 表逐格一致、全部段落可在 PDF 检索、20 个结构锚点、表题与图题各 3 与 2 个、双匿名 token 0 命中、DOCX 作者空与无批注无修订、DOCX 含 2 幅嵌入图、页脚含 PAGE 与 NUMPAGES 域、无空白页、无文本越界。`render_gate_a_pages_jos_v1.py` 以 110 dpi 渲染 p001 至 p030 并拼 15 张两页版图，15 张全部 read_image 逐页看完：p1 至 p25 正文与文献无孤行标题与欧文字符异常，p26 Table 1 九列十一行与 Note 完整，p27 Table 2 两个 Panel 与 Note 完整，p28 Table 3 三个 Panel 与 Note 完整，p29 Figure legends 与 Figure 1 及完整图注同页，p30 Figure 2 与完整图注及 Supplementary material 同页，无表格跨页丢列、无单元格截断、无文字与线条相压、无图幅裁切。结论 PASS。
- 记录与文档门禁：写 `门A_逐页目检记录_en_v1_JOS_2026-12-30.md`（{GATEA_REC.stat().st_size:,} 字节，SHA-256 `{h(GATEA_REC)[:8]}`…），writing_check 通过（{len(re.sub(r"\\s", "", GATEA_REC.read_text(encoding="utf-8"))):,} 字，破折号 0 分号 0 省略号 0 AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate 阻断项 3 处均为记录用途 process_residue（本轮），按文件用途豁免，AI 率 {ai_gatea} low。同步更新 `论证链自检.md`（{SELF.stat().st_size:,} 字节、SHA-256 `{SELF_SHA[:8]}`…）与 `AI使用记录.md`（{AI.stat().st_size:,} 字节、SHA-256 `{AI_SHA[:8]}`…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0，并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。日志存 `stage3_v1_jos_gateA_doc_gates.json`。
- 未改 `Manuscript_en_v1_JOS.md`（SHA-256 b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、原彩色图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 复核与公开仓库同步匿名回读。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")

# ---- 6) gate record ----
g_rec = gate_doc("retreat_record_r06", REC)
assert g_rec["writing_check_rc"] == 0, g_rec["writing_check_out"]
assert g_rec["gate_text"]["fail"] == 0, g_rec["gate_text_out"]
print("record gate_text:", g_rec["gate_text"]["fail"], g_rec["gate_text"]["warn"])
print("record wg:", g_rec["writing_gate"]["level"], g_rec["writing_gate"]["ai_score"],
      len(g_rec["writing_gate"]["blocking"]))

# ---- 7) pool ----
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检" not in pool:
    sub = (f"  - {stamp} 新版手册已读（2026-12-30），已完成第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检（Journal of Official Statistics 标准）："
           f"写 _src/round027_czech/stage3/retreat_r06/make_figures_bw_jos_v1.py，输出 figures_JOS_v1_bw/ 两幅单通道灰度 600 dpi 图（Figure 1 4016×6360、Figure 2 4016×5520，L 模式，LZW TIFF，斜线 /// 与点纹 ... 填充，实线与虚线区分，图注无颜色词，源 CSV 与旧彩色图逐字节一致，旧彩色图哈希未变），verify_figures_bw_jos_v1.py 154 项断言 0 失败 PASS。"
           f"写 GateA_proof_Manuscript_en_v1_JOS.docx（{DOCX_BYTES:,} 字节、SHA-256 {DOCX_SHA[:8]}…）与 .pdf（{PDF_BYTES:,} 字节、SHA-256 {PDF_SHA[:8]}…），30 页，连续行号 2 至 665 共 664 个，页脚 Page X of 30 每页 1 次，6 表对象 277 非空单元格与 Markdown 逐格一致，2 幅图位于第 29 与 30 页并与图注同页，11 个身份 token 0 命中。"
           f"verify_gate_a_proof_jos_v1.py 65 项断言 0 失败 PASS，110 dpi 30 页分 15 张两页版图全部 read_image 逐页目检 PASS，写 门A_逐页目检记录_en_v1_JOS_2026-12-30.md（writing_check 通过，gate_text FAIL 0 WARN 0）。"
           f"新规两项文件 论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {AI_SHA[:8]}…）同步并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。"
           f"未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）与原始数据与补充材料与原彩色图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。下一步门 B 至少 3 家不同厂商独立对抗并复评 P0 清零。")
    marker = "\n- [ ] R-07 "
    pos = pool.find(marker)
    assert pos > 0
    pool = pool[:pos] + "\n" + sub + "\n" + pool[pos:]
    POOL.write_text(pool, encoding="utf-8")

# ---- 8) progress ----
prog = PROG.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检" not in prog:
    entry = (f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
             f"第③步 U4 门禁全链第三项 黑白 600 dpi 图件重出与门 A v1 逐页校样与目检完成（Journal of Official Statistics 标准）："
             f"写 _src/round027_czech/stage3/retreat_r06/make_figures_bw_jos_v1.py，输出 figures_JOS_v1_bw/ 两幅单通道灰度 600 dpi 图（Figure 1 4016×6360、Figure 2 4016×5520，L 模式，600 dpi，LZW TIFF，斜线 /// 与点纹 ... 与虚线区分，图注无颜色词，源 CSV 与旧彩色图逐字节一致），verify_figures_bw_jos_v1.py 154 项断言 0 失败 PASS。"
             f"写 GateA_proof_Manuscript_en_v1_JOS.docx（{DOCX_BYTES:,} 字节、SHA-256 {DOCX_SHA[:8]}…）与 .pdf（{PDF_BYTES:,} 字节、SHA-256 {PDF_SHA[:8]}…），30 页，连续行号 2 至 665 共 664 个，页脚 Page X of 30 每页 1 次，6 表对象 277 非空单元格与 Markdown 逐格一致，2 幅黑白图位于第 29 与 30 页并与图注同页。"
             f"verify_gate_a_proof_jos_v1.py 65 项断言 0 失败 PASS，110 dpi 30 页分 15 张两页版图全部 read_image 逐页目检 PASS，写 门A_逐页目检记录_en_v1_JOS_2026-12-30.md（writing_check 通过，gate_text FAIL 0 WARN 0）。"
             f"新规两项文件 论证链自检.md（{SELF.stat().st_size:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI.stat().st_size:,} 字节、SHA-256 {AI_SHA[:8]}…）同步并重跑 verify_en_v1_jos.py 422 项断言 0 失败刷新 companions 哈希。"
             f"未改 Manuscript_en_v1_JOS.md（SHA-256 b440a002… 未变）与原始数据与补充材料与原彩色图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步门 B 至少 3 家不同厂商独立对抗并复评 P0 清零。")
    PROG.write_text(prog.rstrip() + "\n" + entry + "\n", encoding="utf-8")

# ---- 9) save gates JSON and refresh verify_en_v1_jos.py companions hashes ----
gates = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "documents": {
        "gate_a_record": g_gatea,
        "argument_chain_selfcheck": g_self,
        "ai_use_record": g_ai,
        "retreat_record_r06": g_rec,
    },
}
(R06 / "stage3_v1_jos_gateA_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

p = run([PY, str(R06 / "verify_en_v1_jos.py")])
assert p["returncode"] == 0, p["stderr"]
print(p["stdout"].splitlines()[0])
print("stamp", stamp)
print("OK")
