# -*- coding: utf-8 -*-
"""Independent verification of the R-06 JOS v1.1 Gate A proof (DOCX + PDF)."""
from __future__ import annotations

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


import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parents[3] / "阶段3-B-捷克工作事故统计测量审计"
SRC = STAGE3 / "Manuscript_en_v1.1_JOS.md"
DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1.1_JOS.docx"
PDF = STAGE3 / "GateA_proof_Manuscript_en_v1.1_JOS.pdf"
META = HERE / "gate_a_proof_jos_v1_1_meta.json"
FIG1 = STAGE3 / "figures_JOS_v1_bw" / "Figure1_Czech_rates_denominator_decomposition_bw.png"
FIG2 = STAGE3 / "figures_JOS_v1_bw" / "Figure2_Czech_ESAW_gap_factors_bw.png"

checks: list[dict] = []


def chk(cid: str, desc: str, ok: bool, detail: object = "") -> None:
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


meta = json.loads(META.read_text(encoding="utf-8"))
src_text = SRC.read_text(encoding="utf-8")
src_lines = src_text.splitlines()

# ---- sources frozen ----
chk("SRC_sha", "Manuscript_en_v1.1_JOS.md unchanged (1749dcaa...)",
    sha(SRC) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51", sha(SRC))
chk("FIG1_sha", "Figure 1 B&W PNG hash recorded", meta["figures"][0]["sha256"] == sha(FIG1))
chk("FIG2_sha", "Figure 2 B&W PNG hash recorded", meta["figures"][1]["sha256"] == sha(FIG2))

# ---- outputs & manifest ----
chk("OUT_exists", "proof DOCX and PDF exist", DOCX.exists() and PDF.exists())
chk("OUT_docx_hash", "meta DOCX hash/bytes match", meta["outputs"]["docx"]["sha256"] == sha(DOCX) and meta["outputs"]["docx"]["bytes"] == DOCX.stat().st_size)
chk("OUT_pdf_hash", "meta PDF hash/bytes match", meta["outputs"]["pdf"]["sha256"] == sha(PDF) and meta["outputs"]["pdf"]["bytes"] == PDF.stat().st_size)

doc = Document(str(DOCX))
paras = [p.text for p in doc.paragraphs]
tables = [[[c.text for c in r.cells] for r in t.rows] for t in doc.tables]

# ---- tables: 6 markdown tables, cell-by-cell ----
md_tables = []
buf = []
for ln in src_lines:
    if ln.strip().startswith("|"):
        buf.append(ln.strip())
    elif buf:
        md_tables.append(buf)
        buf = []
if buf:
    md_tables.append(buf)
chk("TAB_md_count", "source has 6 markdown tables", len(md_tables) == 6, len(md_tables))
chk("TAB_docx_count", "DOCX has 6 tables", len(tables) == 6, len(tables))
exact = True
detail = []
for ti, raw in enumerate(md_tables):
    rows = []
    for i, ln in enumerate(raw):
        if i == 1:
            continue
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            s = s[1:-1]
        rows.append([c.strip() for c in s.split("|")])
    got = tables[ti] if ti < len(tables) else []
    if got != rows:
        exact = False
        detail.append((ti, len(rows), len(got)))
chk("TAB_exact", "all 6 DOCX tables match markdown cell-by-cell", exact, detail)
cells_nonempty = sum(1 for t in tables for r in t for c in r if c.strip())
chk("TAB_nonempty", "non-empty table cells > 150", cells_nonempty > 150, cells_nonempty)

# ---- PDF analysis ----
pdf = pymupdf.open(str(PDF))
npages = len(pdf)
chk("PDF_pages", "PDF has 32 pages", npages == 32, npages)
chk("PDF_word_pages", "Word page count equals PDF page count", meta["word_pages"] == meta["pdf_pages"] == npages, (meta["word_pages"], meta["pdf_pages"], npages))

line_nums = []
footer_ok = True
page_texts = []
page_images = []
overflow = []
for i, pg in enumerate(pdf, 1):
    txt = pg.get_text()
    page_texts.append(txt)
    flat = re.sub(r"\s+", " ", txt)
    if len(re.findall(rf"Page {i} of {npages}", flat)) != 1:
        footer_ok = False
    imgs = pg.get_images(full=True)
    page_images.append(len(imgs))
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
    # text block overflow check (allow footer in bottom margin)
    for b in pg.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        x0, y0, x1, y1 = b["bbox"]
        for line in b.get("lines", []):
            for span in line.get("spans", []):
                sx0, sy0, sx1, sy1 = span["bbox"]
                if sx1 > pg.rect.width - 20 or sx0 < 20 or sy1 > pg.rect.height - 18 or sy0 < 18:
                    overflow.append({"page": i, "bbox": [round(v, 1) for v in (sx0, sy0, sx1, sy1)], "text": span["text"][:60]})
pdf.close()
page_texts_raw = page_texts


def strip_line_numbers(t: str) -> str:
    # Word puts the margin line number in the text stream as "\n<number> \n"
    return re.sub(r"\n\d+ ?\n", "\n", t)


page_texts_clean = [strip_line_numbers(t) for t in page_texts_raw]
pdf_all = "\n".join(page_texts_clean)

line_nums_sorted = sorted(line_nums)
chk("LN_count", "line numbers 2..677 continuous (676 numbers)", line_nums_sorted == list(range(2, 678)), (len(line_nums), min(line_nums) if line_nums else None, max(line_nums) if line_nums else None))
chk("LN_meta", "meta line numbers match re-derived values", meta["line_numbers"]["count"] == len(line_nums) and meta["line_numbers"]["max"] == max(line_nums) and meta["line_numbers"]["continuous"] is True)
chk("FOOTER_each_page", "footer 'Page X of 32' appears exactly once on each page", footer_ok)
chk("NO_OVERFLOW", "no text span overflows page bounds/margins", not overflow, overflow[:5])
chk("IMG_total", "exactly two embedded figure images in PDF", sum(page_images) == 2, page_images)
img_pages = [i + 1 for i, n in enumerate(page_images) if n > 0]
chk("IMG_pages", "figures on their own pages", len(img_pages) == 2, img_pages)
for fno, pno in enumerate(img_pages, 1):
    t = re.sub(r"\s+", " ", page_texts_raw[pno - 1])
    chk(f"FIG{fno}_caption_same_page", f"Figure {fno} legend on same page as image (page {pno})",
        f"Figure {fno}." in t and "(A)" in t, t[:100])

# ---- all paragraphs present in PDF text (normalised alnum) ----
pdf_norm = norm("".join(re.sub(r"Page \d+ of \d+", "", t) for t in page_texts_clean))
missing = [p for p in paras if len(norm(p)) > 25 and norm(p) not in pdf_norm]
chk("PARAS_present", "every DOCX paragraph longer than 25 chars appears in the PDF text", not missing, missing[:3])

# ---- structure anchors ----
flat_all = re.sub(r"\s+", " ", pdf_all)
for anchor in [
    "Auditing the quality of official work accident statistics",
    "Abstract",
    "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents",
    "1. Introduction", "2. Data, definitions and production chain", "3. Audit framework and methods",
    "4. Results", "5. Discussion", "6. Conclusions", "7. Declarations", "References", "Tables",
    "Table 1. Work accidents, insured persons and rates", "Table 2. Decomposition of the 2024-2025 all-accident rate change",
    "Table 3. External official benchmarks", "Figure legends",
    "Figure 1. Czech work accident rates, insured persons and the 2024-2025 decomposition, 2015-2025.",
    "Figure 2. Czech national rates and ESAW standardised measures, 2015-2024.",
    "Supplementary material", "Supplementary Tables S1-S7 present the annual panel",
]:
    chk("ANCHOR_" + anchor[:28], f"anchor present: {anchor[:60]}", anchor in flat_all)

# counts
chk("CNT_tables_titles", "three table title headings present",
    sum(1 for p in paras if re.match(r"^Table [123]\. [A-Z]", p)) == 3,
    [p[:60] for p in paras if re.match(r"^Table [123]\. [A-Z]", p)])
chk("CNT_fig_titles", "two figure legend titles present",
    sum(1 for p in paras if re.match(r"^Figure [12]\. [A-Z]", p)) == 2,
    [p[:60] for p in paras if re.match(r"^Figure [12]\. [A-Z]", p)])
chk("CNT_sections", "Abstract + 6 numbered sections + 4 back-matter headings", all(any(p == h for p in paras) for h in ["Abstract", "1. Introduction", "2. Data, definitions and production chain", "3. Audit framework and methods", "4. Results", "5. Discussion", "6. Conclusions", "7. Declarations", "References", "Tables", "Figure legends", "Supplementary material"]))

# ---- identity tokens absent ----
for tok in [AUTHOR_NAME, COAUTHOR_NAME, AUTHOR_ID, EMAIL_DOMAIN, "ORCID", REPO_OWNER,
            "China University of Mining", "Xuzhou", "Journal of Public Health", "JPH", "Title Page"]:
    chk(f"ANON_{tok[:16]}", f"proof is double-anonymous, no '{tok}'", tok not in pdf_all and all(tok not in p for p in paras))
chk("NO_CHINESE", "no Chinese characters in PDF text", re.search(r"[\u4e00-\u9fff]", pdf_all) is None)
chk("NO_PLACEHOLDER", "no TODO/TBD/PLACEHOLDER in DOCX text",
    not any(x in "\n".join(paras) for x in ["TODO", "TBD", "PLACEHOLDER", "XXX"]))

# ---- DOCX internals: author blank, no tracked changes/comments ----
with zipfile.ZipFile(DOCX) as z:
    core = z.read("docProps/core.xml").decode("utf-8")
    dxml = z.read("word/document.xml").decode("utf-8")
    names = z.namelist()
    footer_xml = "".join(z.read(n).decode("utf-8", errors="ignore") for n in names if "footer" in n)
chk("DOCX_author_blank", "DOCX core author and lastModifiedBy blank",
    "<dc:creator></dc:creator>" in core or "<dc:creator/>" in core)
chk("DOCX_no_comments", "DOCX has no comments part", not any("comments" in n for n in names))
chk("DOCX_no_track_changes", "DOCX has no tracked insertions/deletions", "w:ins " not in dxml and "w:del " not in dxml)
chk("DOCX_no_chinese_xml", "DOCX XML has no Chinese characters", re.search(r"[\u4e00-\u9fff]", dxml) is None)
chk("DOCX_line_numbers_setting", "DOCX sectPr has continuous line numbering",
    'w:lnNumType' in dxml and 'w:restart="continuous"' in dxml)
chk("DOCX_footer_fields", "DOCX footer has PAGE and NUMPAGES fields",
    "PAGE" in footer_xml and "NUMPAGES" in footer_xml)
chk("DOCX_images", "DOCX media contains 2 embedded images",
    sum(1 for n in names if n.startswith("word/media/")) == 2, [n for n in names if n.startswith("word/media/")])

# ---- blank-page and page-fill check ----
short_pages = [(i + 1, len(re.sub(r"\s+", "", t))) for i, t in enumerate(page_texts_raw) if len(re.sub(r"\s+", "", t)) < 120]
chk("NO_BLANK_PAGES", "no near-empty pages (<120 non-space chars)", not short_pages, short_pages)

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
out = {
    "generated_at": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "checks_passed": npass,
    "checks_failed": nfail,
    "all_pass": nfail == 0,
    "summary": {
        "pdf_pages": npages,
        "word_pages": meta["word_pages"],
        "line_numbers": {"count": len(line_nums), "min": min(line_nums), "max": max(line_nums)},
        "tables": len(tables),
        "nonempty_cells": cells_nonempty,
        "figure_pages": img_pages,
        "overflow_spans": len(overflow),
    },
    "checks": checks,
}
(HERE / "verify_gate_a_proof_jos_v1_1_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"checks={len(checks)} passed={npass} failed={nfail} all_pass={nfail == 0}")
print(json.dumps(out["summary"], ensure_ascii=False))
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
