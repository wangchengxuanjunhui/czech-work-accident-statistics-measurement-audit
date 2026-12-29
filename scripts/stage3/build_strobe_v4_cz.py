# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v4_Czech.md for Manuscript_draft_v0.4.md (210 lines)."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V3 = S3 / "STROBE_checklist_en_v3_Czech.md"
MS04 = S3 / "Manuscript_draft_v0.4.md"
OUT = S3 / "STROBE_checklist_en_v4_Czech.md"

ms04 = MS04.read_text(encoding="utf-8")
lines04 = ms04.splitlines()
assert len(lines04) == 210

t = V3.read_text(encoding="utf-8")
assert "`Manuscript_draft_v0.3.md` (210 lines)" in t
repl = [
    ("`Manuscript_draft_v0.3.md` (210 lines)", "`Manuscript_draft_v0.4.md` (210 lines)"),
    ("Section and line (Manuscript_draft_v0.3.md)", "Section and line (Manuscript_draft_v0.4.md)"),
    ("Structured Background, Methods, Results and Conclusions, 233 words including section labels",
     "Structured Background, Methods, Results and Conclusions, 247 words including section labels"),
    ("What this study adds (lines 95-97)", "What does your manuscript add (lines 95-97)"),
]
for old, new in repl:
    assert old in t, old[:60]
    t = t.replace(old, new)

checks = {
    1: "# Denominators", 11: "**Methods**", 27: "We asked four questions:", 31: "### Study design and reporting",
    35: "### Data sources and frozen files", 39: "### Definitions", 45: "A1 recomputed each published rate",
    53: "From 2015 to 2025 all work accidents fell", 73: "In 2025 the 20 CZ-NACE sections",
    83: "The eight sensitivity groups", 89: "First, the 2024-2025 rise",
    91: "### What is already known on this topic", 95: "### What does your manuscript add",
    99: "### Implications for public health practice", 105: "### Limitations of this study",
    109: "## Conclusions", 111: "Czech work accident statistics are usable", 117: "**Funding**",
    119: "**Competing interests**", 200: "### Figure legends", 210: "![Figure 2]",
}
for ln, prefix in checks.items():
    assert lines04[ln - 1].startswith(prefix), (ln, lines04[ln - 1][:60], prefix)
items = [l for l in t.splitlines() if re.match(r"^\| \d+[a-z]? ", l)]
reported = [l for l in items if "| Reported |" in l]
na = [l for l in items if "| Not applicable |" in l]
assert len(items) == 34 and len(reported) == 33 and len(na) == 1
OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("lines", len(t.splitlines()), "items", len(items), "reported", len(reported), "na", len(na))
assert "Manuscript_draft_v0.3.md" not in t and "233 words" not in t
