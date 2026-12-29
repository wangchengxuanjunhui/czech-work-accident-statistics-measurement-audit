# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v2_Czech.md for Manuscript_draft_v0.2.md (213 lines).

Anchors for lines 1-201 are unchanged from v1 (the v0.2 edits before line 202
were in-place substitutions of identical line count); Table 3 moved to
Supplementary Table S6 and the figure legend section moved to lines 203-213.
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
V1 = S3 / "STROBE_checklist_en_v1_Czech.md"
MS02 = S3 / "Manuscript_draft_v0.2.md"
OUT = S3 / "STROBE_checklist_en_v2_Czech.md"

ms02 = MS02.read_text(encoding="utf-8")
lines02 = ms02.splitlines()
nlines = len(lines02)
assert nlines == 213

t = V1.read_text(encoding="utf-8")
assert "`Manuscript_draft_v0.1.md` (237 lines)" in t

repl = [
    ("`Manuscript_draft_v0.1.md` (237 lines)", f"`Manuscript_draft_v0.2.md` ({nlines} lines)"),
    ("Section and line (Manuscript_draft_v0.1.md)", "Section and line (Manuscript_draft_v0.2.md)"),
    ("Supplementary Tables S1-S5", "Supplementary Tables S1-S6"),
    ("Supplementary Tables S1-S4", "Supplementary Tables S1-S6"),
    ("Tables 1-3 notes", "Tables 1-2 and Supplementary Table S6 notes"),
    ("Tables 1-3 and Supplementary Tables S1-S4", "Tables 1-2 and Supplementary Tables S1-S6"),
    ("Tables 1-3 and Supplementary Tables S1-S6", "Tables 1-2 and Supplementary Tables S1-S6"),
    ("Tables 1-3; Figure 1 legend (lines 235-237)", "Tables 1-2; Figure legends (lines 203-213); Supplementary Table S6"),
    ("Tables 1-3", "Tables 1-2 and Supplementary Table S6"),
    ("Figure 1 legend (lines 235-237)", "Figure legends (lines 203-213)"),
]
for old, new in repl:
    t = t.replace(old, new)

# sanity checks on the v0.2 line anchors that appear in the checklist
checks = {
    1: "# Denominators",
    11: "**Methods**",
    27: "We asked four questions.",
    31: "### Study design and reporting",
    35: "### Data sources and frozen files",
    39: "### Definitions",
    45: "A1 recomputed each published rate",
    47: "Calculations used Python 3.14",
    53: "From 2015 to 2025 all work accidents fell",
    69: "### Two definitions",
    73: "In 2025 the 20 CZ-NACE sections",
    81: "### Sensitivity checks",
    87: "### Main findings of this study",
    89: "First, the 2024-2025 rise",
    91: "### What is already known on this topic",
    95: "### What this study adds",
    99: "### Implications for public health practice",
    103: "For prevention, manufacturing",
    105: "### Limitations of this study",
    109: "## Conclusions",
    111: "Czech work accident statistics are usable",
    117: "**Funding**",
    119: "**Competing interests**",
    203: "### Figure legends",
    213: "![Figure 2]",
}
for ln, prefix in checks.items():
    assert lines02[ln - 1].startswith(prefix), (ln, lines02[ln - 1][:60], prefix)

items = [l for l in t.splitlines() if re.match(r"^\| \d+[a-z]? ", l)]
reported = [l for l in items if "| Reported |" in l]
na = [l for l in items if "| Not applicable |" in l]
assert len(items) == 34 and len(reported) == 33 and len(na) == 1

OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("lines", len(t.splitlines()), "items", len(items), "reported", len(reported), "na", len(na))
assert "Manuscript_draft_v0.1.md" not in t and "237 lines" not in t
