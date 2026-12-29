# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v5_Czech.md for Manuscript_draft_v0.5.md (210 lines)."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V4 = S3 / "STROBE_checklist_en_v4_Czech.md"
MS05 = S3 / "Manuscript_draft_v0.5.md"
OUT = S3 / "STROBE_checklist_en_v5_Czech.md"

ms05 = MS05.read_text(encoding="utf-8")
lines05 = ms05.splitlines()
assert len(lines05) == 210

t = V4.read_text(encoding="utf-8")
assert t.count("Manuscript_draft_v0.4.md") == 2
t = t.replace("Manuscript_draft_v0.4.md", "Manuscript_draft_v0.5.md")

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
    assert lines05[ln - 1].startswith(prefix), (ln, lines05[ln - 1][:60], prefix)
items = [l for l in t.splitlines() if re.match(r"^\| \d+[a-z]? ", l)]
reported = [l for l in items if "| Reported |" in l]
na = [l for l in items if "| Not applicable |" in l]
partial = [l for l in items if "| Partial |" in l]
assert len(items) == 34 and len(reported) == 33 and len(na) == 1 and len(partial) == 0
OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("lines", len(t.splitlines()), "items", len(items), "reported", len(reported), "na", len(na))
assert "Manuscript_draft_v0.4.md" not in t
