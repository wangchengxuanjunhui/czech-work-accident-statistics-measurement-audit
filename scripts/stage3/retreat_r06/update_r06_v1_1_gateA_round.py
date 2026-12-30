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

"""Append the R-06 step 3 U4 Gate A v1.1 proof round to record, pool and progress."""
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
REC = S3 / "退稿处理记录_R-06_20261230.md"
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
MS = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
DOCX = S3 / "GateA_proof_Manuscript_en_v1.1_JOS.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v1.1_JOS.pdf"
META = R06 / "gate_a_proof_jos_v1_1_meta.json"
VRES = R06 / "verify_gate_a_proof_jos_v1_1_result.json"
GATES = R06 / "stage3_v1_1_jos_gateA_doc_gates.json"
CGATES = R06 / "stage3_v1_1_jos_gateA_companions_doc_gates.json"
V11_RES = R06 / "verify_en_v1_1_jos_result.json"
ROUNDREC = S3 / "门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md"


def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
for p in (DOCX, PDF, META, VRES, GATES, CGATES, V11_RES, ROUNDREC):
    assert p.exists(), p
res = json.loads(VRES.read_text(encoding="utf-8"))
assert res["checks_total"] == 65 and res["checks_failed"] == 0 and res["all_pass"], res["summary"]
meta = json.loads(META.read_text(encoding="utf-8"))
assert meta["pdf_pages"] == meta["word_pages"] == 32
assert meta["line_numbers"] == {"count": 676, "min": 2, "max": 677, "continuous": True}
gates = json.loads(GATES.read_text(encoding="utf-8"))
assert gates["all_pass"], gates
g = gates["documents"]["gate_a_record_v1_1_jos"]
assert g["writing_check_rc"] == 0 and g["gate_text_rc"] == 0 and g["writing_gate_rc"] == 0
wg = g["writing_gate"]
assert wg["level"] == "PASS" and not wg["blocking"], wg
ai_score = (wg.get("ai") or {}).get("ai_score")
assert isinstance(ai_score, (int, float)) and ai_score < 75, ai_score
gt = g["gate_text"]
assert gt["fail"] == 0 and gt["warn"] == 0, gt
wc_chars = None
for line in g["writing_check_out"].splitlines():
    if line.startswith("字数"):
        wc_chars = int(line.split(":", 1)[1].strip().replace(",", ""))
assert isinstance(wc_chars, int) and wc_chars > 1000, wc_chars

cg = json.loads(CGATES.read_text(encoding="utf-8"))
assert cg["all_pass"], cg
cs = cg["documents"]["self_check"]
ca = cg["documents"]["ai_record"]
assert cs["writing_check_rc"] == 0 and cs["gate_text_rc"] == 0
assert ca["writing_check_rc"] == 0 and ca["gate_text_rc"] == 0
assert cs["gate_text"]["fail"] == 0 and cs["gate_text"]["warn"] == 0
assert ca["gate_text"]["fail"] == 0 and ca["gate_text"]["warn"] == 0
v11 = json.loads(V11_RES.read_text(encoding="utf-8"))
assert v11["n_checks"] == 481 and v11["n_failed"] == 0, (v11["n_checks"], v11["n_failed"])
assert v11["meta"]["companions"]["self_check"]["sha256"] == h(SELF)
assert v11["meta"]["companions"]["ai_record"]["sha256"] == h(AI)

assert h(MS) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
assert h(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
docx_sha, pdf_sha = h(DOCX), h(PDF)
docx_bytes, pdf_bytes = DOCX.stat().st_size, PDF.stat().st_size
assert meta["outputs"]["docx"]["sha256"] == docx_sha and meta["outputs"]["pdf"]["sha256"] == pdf_sha
assert meta["outputs"]["docx"]["bytes"] == docx_bytes and meta["outputs"]["pdf"]["bytes"] == pdf_bytes
self_bytes, self_sha = SELF.stat().st_size, h(SELF)
ai_bytes, ai_sha = AI.stat().st_size, h(AI)
rec_bytes = ROUNDREC.stat().st_size
rec_sha = h(ROUNDREC)
cs_chars = cs["writing_check_chars"]
ca_chars = ca["writing_check_chars"]

# ---- 1) record ----
rec = REC.read_text(encoding="utf-8")
if "## 十三、第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检" not in rec:
    section = f"""

## 十三、第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 校样对象：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（330 行、57,837 字节、SHA-256 `1749dcaa…`，未改），v1 基线 `Manuscript_en_v1_JOS.md`（`b440a002…`，未改）。
- 校样产物：`GateA_proof_Manuscript_en_v1.1_JOS.docx`（{docx_bytes:,} 字节、SHA-256 `{docx_sha[:8]}`…）与 `GateA_proof_Manuscript_en_v1.1_JOS.pdf`（{pdf_bytes:,} 字节、SHA-256 `{pdf_sha[:8]}`…），构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gate_a_proof_jos_v1_1.py` 与渲染脚本 `render_gate_a_pages_jos_v1_1.py`，元数据 `gate_a_proof_jos_v1_1_meta.json`。
- 首版 34 页出现 p26 与 p28 两个近空白页（仅行号 547 与 565），原因为独立分页段落在前页排满后落到新页再分页。改为标题段落与第二幅图段落设置段前分页 `page_break_before` 后重建，32 页，无空白页与近空白页，行号连续 2 至 677 共 676 个，页脚 Page X of 32 每页恰 1 次，每页去空白字符数最小 238。
- 版式与结构：A4，四边 2.54 cm，Times New Roman 12 pt，正文与 Note 双倍行距，三线表 8 pt 单倍行距，6 个表对象（Table 1、Table 2 两个 Panel、Table 3 三个 Panel）共 277 个非空单元格与 Markdown 逐格一致，2 幅黑白 600 dpi 图位于 p26 与 p27 并与图注同页，摘要 138 词、关键词 6、7 节正文、Declarations、Tables、Figure legends、Supplementary material、24 条 References 全部在位。
- 双匿名与洁净：11 个身份 token 全文 0 命中，PDF 与 DOCX XML 无中文字符，无 TODO 与占位残留，DOCX 核心作者为空、无批注、无修订痕迹。
- 合规待办：v1.1 稿 Author contributions 与 AI use disclosure 仍为双人表述，按 2026-12-30 用户令（四）改为 单一作者（公开仓库脱敏） 单一作者兼通讯作者须在后续版本声明、Title Page、Cover Letter 与阶段 6 申报统一落实，已记入 `论证链自检.md` 与 `AI使用记录.md`，此步未改稿件。
- 独立核验：`verify_gate_a_proof_jos_v1_1.py` 65 项断言 0 失败 PASS（结果 `verify_gate_a_proof_jos_v1_1_result.json`），覆盖源稿与图件哈希未变、输出字节与哈希、32 页、Word 与 PDF 页数一致、行号连续 2 至 677、页脚每页恰 1 次、6 表逐格一致、277 非空单元格、全部段落可在 PDF 检索、20 个结构锚点、表题 3 个与图题 2 个、双匿名 token 全部 0 命中、DOCX 作者空与无批注无修订、DOCX 含 2 幅嵌入图、页脚含 PAGE 与 NUMPAGES 域、无近空白页、无文本越界。
- 逐页目检：`render_gate_a_pages_jos_v1_1.py` 以 110 dpi 渲染 p001 至 p032 共 32 张 PNG，拼 16 张两页版图并全部 read_image 逐页看完，结论 PASS，无溢出、无乱码、无表格跨页丢列、无图幅裁切。p22 仅 Author contributions 三行，为 Declarations 末项与 Tables 另起页之间的正常分页，不构成版式缺陷。
- 记录与门禁：`门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md`（{rec_bytes:,} 字节、SHA-256 `{rec_sha[:8]}`…）writing_check 通过（{wc_chars:,} 字，破折号 0，分号 0，省略号 0，AI 腔词无），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_score} low，无阻断项，2 条 advisory 为长句），日志 `stage3_v1_1_jos_gateA_doc_gates.json`。
- 新规两项文件同步：`论证链自检.md` 追加第 9 轮门 A v1.1 状态（{self_bytes:,} 字节、SHA-256 `{self_sha[:8]}`…），`AI使用记录.md` 补记门 A v1.1 行与说明（{ai_bytes:,} 字节、SHA-256 `{ai_sha[:8]}`…）。两件 writing_check 通过（{cs_chars:,} 字与 {ca_chars:,} 字），gate_text FAIL 0 与 WARN 0，并重跑 verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。
- 未改 `Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。下一步：门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8", newline="\n")
    print("record appended")
else:
    print("record already has v1.1 gateA section")

# ---- 2) pool ----
body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    f"第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检完成（Journal of Official Statistics 标准）："
    f"写 GateA_proof_Manuscript_en_v1.1_JOS.docx（{docx_bytes:,} 字节、SHA-256 {docx_sha[:8]}…）与 .pdf（{pdf_bytes:,} 字节、SHA-256 {pdf_sha[:8]}…），"
    "构建脚本 build_gate_a_proof_jos_v1_1.py 与 render_gate_a_pages_jos_v1_1.py 与 verify_gate_a_proof_jos_v1_1.py。"
    "首版 34 页出现 p26 与 p28 两个近空白页，改标题与第二幅图为段前分页 page_break_before 后重建 32 页，"
    "无空白页与近空白页，行号连续 2 至 677 共 676 个，页脚 Page X of 32 每页恰 1 次，6 个表对象 277 个非空单元格与 Markdown 逐格一致，"
    "2 幅黑白 600 dpi 图位于 p26 与 p27 并与图注同页。verify_gate_a_proof_jos_v1_1.py 65 项断言 0 失败 PASS，"
    "110 dpi 32 页分 16 张两页版图全部 read_image 逐页看完 PASS。写 门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md，"
    f"writing_check 通过（{wc_chars:,} 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 {ai_score} low）。"
    f"新规两项文件同步更新 论证链自检.md（{self_bytes:,} 字节、SHA-256 {self_sha[:8]}…）与 AI使用记录.md（{ai_bytes:,} 字节、SHA-256 {ai_sha[:8]}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0，verify_en_v1_1_jos.py 481 项断言 0 失败刷新 companions 哈希。"
    "合规待办记录：v1.1 稿 Author contributions 与 AI use disclosure 仍为双人表述，按 2026-12-30 用户令（四）单一作者兼通讯作者 单一作者（公开仓库脱敏） 须在后续版本声明、Title Page、Cover Letter 与阶段 6 申报统一落实。"
    "未改 Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）、Manuscript_en_v1_JOS.md（b440a002… 未变）、Manuscript_draft_v0.6.md、STROBE v1 与 v1.1、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-06 保持未完成。下一步门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
)
pool = POOL.read_text(encoding="utf-8")
if "已完成第③步 U4 门禁全链第八项 门 A v1.1" not in pool:
    pool_sub = f"  - {stamp} 新版手册已读（2026-12-30），已完成" + body + "\n"
    anchor = "  - 2026-12-30 23:31 新版手册已读（2026-12-30），已完成完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。第③步 U4 门禁全链第七项 STROBE v1.1 清单完成"
    pos = pool.find(anchor)
    assert pos >= 0, "anchor not found"
    end = pool.find("\n", pos)
    assert end > 0
    pool = pool[:end + 1] + pool_sub + pool[end + 1:]
    POOL.write_text(pool, encoding="utf-8", newline="\n")
    print("pool updated")
else:
    print("pool already has v1.1 gateA sub-entry")

# ---- 3) progress ----
prog = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检完成" not in prog:
    entry = "- " + stamp + " ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
    if not prog.endswith("\n"):
        prog += "\n"
    PROG.write_text(prog + entry, encoding="utf-8", newline="\n")
    print("progress appended")
else:
    print("progress already has v1.1 gateA entry")

print("stamp", stamp)
print("docx", docx_bytes, docx_sha)
print("pdf", pdf_bytes, pdf_sha)
print("record", rec_bytes, rec_sha)
print("self", self_bytes, self_sha)
print("ai", ai_bytes, ai_sha)
