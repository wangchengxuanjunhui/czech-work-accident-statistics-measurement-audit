# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v3_Czech.md for Manuscript_draft_v0.3.md (210 lines).

v0.3 anchors: sections up to Declarations keep the v0.2 line numbers; the reference
list shrinks from 23 to 20 entries so Tables start at line 152 and Figure legends
run from line 200 to line 210. Item 6b wording is corrected to the official STROBE
item and the header reference is harmonised with reference 11 (J Clin Epidemiol 2008).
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
V2 = S3 / "STROBE_checklist_en_v2_Czech.md"
MS03 = S3 / "Manuscript_draft_v0.3.md"
OUT = S3 / "STROBE_checklist_en_v3_Czech.md"

ms03 = MS03.read_text(encoding="utf-8")
lines03 = ms03.splitlines()
nlines = len(lines03)
assert nlines == 210, nlines

t = V2.read_text(encoding="utf-8")
assert "`Manuscript_draft_v0.2.md` (213 lines)" in t

repl = [
    ("`Manuscript_draft_v0.2.md` (213 lines)", f"`Manuscript_draft_v0.3.md` ({nlines} lines)"),
    ("Section and line (Manuscript_draft_v0.2.md)", "Section and line (Manuscript_draft_v0.3.md)"),
    ("Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X",
     "J Clin Epidemiol. 2008;61(4):344-349. doi:10.1016/j.jclinepi.2007.11.008"),
    ("Figure legends (lines 203-213)", "Figure legends (lines 200-210)"),
    ("| 6b | Give the numbers of individuals at each stage of the study (matching, eligibility, included) and reasons for non-participation | Not applicable (aggregate tables only); Results (lines 53-79); Supplementary Tables S1-S6 | Not applicable | No individual participants; cell-level analogue is 11 years x 12 cells = 132 annual-report cells, 120 overlap cells, 20 NACE sections, six size classes and 13 frozen source files |",
     "| 6b | For matched studies, give matching criteria and the number of individuals in each group | Not applicable (aggregate tables only); Results (lines 53-79); Supplementary Tables S1-S6 | Not applicable | No matched design and no individual participants; cell-level analogue is 11 years x 12 cells = 132 annual-report cells, 120 overlap cells, 20 NACE sections, six size classes and 13 frozen source files |"),
]
for old, new in repl:
    assert old in t, old[:70]
    t = t.replace(old, new)

# sanity checks on the v0.3 line anchors that appear in the checklist
checks = {
    1: "# Denominators",
    11: "**Methods**",
    27: "We asked four questions:",
    31: "### Study design and reporting",
    35: "### Data sources and frozen files",
    39: "### Definitions",
    45: "A1 recomputed each published rate",
    53: "From 2015 to 2025 all work accidents fell",
    73: "In 2025 the 20 CZ-NACE sections",
    83: "The eight sensitivity groups",
    89: "First, the 2024-2025 rise",
    91: "### What is already known on this topic",
    95: "### What this study adds",
    99: "### Implications for public health practice",
    105: "### Limitations of this study",
    109: "## Conclusions",
    111: "Czech work accident statistics are usable",
    117: "**Funding**",
    119: "**Competing interests**",
    200: "### Figure legends",
    210: "![Figure 2]",
}
for ln, prefix in checks.items():
    assert lines03[ln - 1].startswith(prefix), (ln, lines03[ln - 1][:60], prefix)

items = [l for l in t.splitlines() if re.match(r"^\| \d+[a-z]? ", l)]
reported = [l for l in items if "| Reported |" in l]
na = [l for l in items if "| Not applicable |" in l]
assert len(items) == 34 and len(reported) == 33 and len(na) == 1

OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("lines", len(t.splitlines()), "items", len(items), "reported", len(reported), "na", len(na))
assert "Manuscript_draft_v0.2.md" not in t and "213 lines" not in t and "203-213" not in t
