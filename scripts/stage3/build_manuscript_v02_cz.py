# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.2 from v0.1: embed two figures (Figure 1 and
Figure 2) and move Table 3 to Supplementary Table S6 so the JPH display-item
limit (<=4 tables or figures) holds with 2 tables + 2 figures.

Reads v0.1 and figures/figure_captions.md; writes v0.2 only. Does not touch v0.1.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V01 = S3 / "Manuscript_draft_v0.1.md"
V02 = S3 / "Manuscript_draft_v0.2.md"
CAP = S3 / "figures" / "figure_captions.md"

text = V01.read_text(encoding="utf-8")
cap_text = CAP.read_text(encoding="utf-8")
assert V01.read_bytes() == V01.read_bytes()

# ---- in-line edits (each must occur exactly once)
edits = [
    (
        "The unit of analysis was the published table cell or annual series, and no individual-level records were used.",
        "The unit of analysis was the published table cell or annual series. No individual-level records were used.",
    ),
    (
        "with the fatal rate falling from 2.91 to 1.85 per 100,000 (Table 1).",
        "with the fatal rate falling from 2.91 to 1.85 per 100,000 (Table 1, Figure 1A).",
    ),
    (
        "In 2024-2025 the pattern reversed.",
        "In 2024-2025 this reversed.",
    ),
    (
        "The increase came from the denominator rather than the numerator (Table 2, Figure 1).",
        "The increase came from the denominator rather than the numerator (Table 2, Figure 1C).",
    ),
    (
        "the 2024 rate 765.5 instead of 919.56, and the 2024-2025 rate change +21.30% instead of +0.98%.",
        "the 2024 rate 765.5 instead of 919.56, and the 2024-2025 rate change +21.30% instead of +0.98% (Figure 1D).",
    ),
    (
        "while female fatal accidents stayed at 4 (Table 3).",
        "while female fatal accidents stayed at 4 (Table S6).",
    ),
    (
        "25.93% and 45.58% higher (Table 3, Figure 1).",
        "25.93% and 45.58% higher (Table S6, Figure 2).",
    ),
    (
        "Full results are in Supplementary Tables S1-S4.",
        "Full results are in Supplementary Tables S1-S6.",
    ),
    (
        "The 2025 report states that from 2024 DPP workers are not included, and footnote 3",
        "The 2025 report states that from 2024 DPP workers are excluded, and footnote 3",
    ),
]
for old, new in edits:
    n = text.count(old)
    assert n == 1, (old[:60], n)
    text = text.replace(old, new)

# ---- remove Table 3 section from the main text (moves to Supplementary Table S6)
idx_t3 = text.index("### Table 3. Cross-source comparisons")
idx_fig = text.index("### Figure 1 legend")
text = text[:idx_t3] + text[idx_fig:]

# ---- replace figure legend section with the two captions from figure_captions.md
cap_body = cap_text.split("# Figure captions", 1)[1].strip()
cap_paras = [p.strip() for p in cap_body.split("\n\n") if p.strip()]
assert len(cap_paras) == 2, len(cap_paras)
assert cap_paras[0].startswith("**Figure 1.") and cap_paras[1].startswith("**Figure 2.")
embed1 = "![Figure 1](figures/Figure1_Czech_rates_denominator_decomposition.png)"
embed2 = "![Figure 2](figures/Figure2_Czech_ESAW_gap_factors.png)"
assert (S3 / "figures" / "Figure1_Czech_rates_denominator_decomposition.png").exists()
assert (S3 / "figures" / "Figure2_Czech_ESAW_gap_factors.png").exists()
legends_block = f"{cap_paras[0]}\n\n{embed1}\n\n{cap_paras[1]}\n\n{embed2}\n"
idx_fig = text.index("### Figure 1 legend")
text = text[:idx_fig] + "### Figure legends\n\n" + legends_block

V02.write_text(text, encoding="utf-8", newline="\n")

lines = text.splitlines()
print("wrote", V02)
print("bytes", V02.stat().st_size, "lines", len(lines), "sha256", hashlib.sha256(V02.read_bytes()).hexdigest())

# ---- structural report
mi = text.index("## Introduction")
mdecl = text.index("## Declarations")
body = "\n".join(l for l in text[mi:mdecl].splitlines() if not l.startswith("#"))
body_words = len(re.findall(r"\S+", body))
incl_words = len(re.findall(r"\S+", text[mi:mdecl]))
m = re.search(r"## Abstract\n(.*?)\n## Introduction", text, re.S)
abs_txt = m.group(1).split("**Keywords:**")[0]
abs_words = len(re.findall(r"\S+", abs_txt))
print("abstract_words", abs_words, "body_words", body_words, "incl_headings_words", incl_words)
print("tables", len(re.findall(r"^### Table \d+\.", text, re.M)))
print("figure_legends_section", "### Figure legends" in text)
print("figure1_in_text", "**Figure 1." in text, "figure2_in_text", "**Figure 2." in text)
print("table3_removed", "### Table 3." not in text, "table_s6_ref", "(Table S6)" in text, "(Table S6, Figure 2)" in text)
assert body_words <= 3000 and incl_words <= 3000 and abs_words <= 250
for i, l in enumerate(lines, 1):
    if l.startswith("## ") or l.startswith("### Table") or l.startswith("### Figure"):
        print(f"{i}: {l[:90]}")
