# -*- coding: utf-8 -*-
"""Build Supplementary_Tables_S1_S6_Czech_v04.md from v03 (v0.4: fatal-gap rounding convention notes)."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
SRC = S3 / "Supplementary_Tables_S1_S6_Czech_v03.md"
OUT = S3 / "Supplementary_Tables_S1_S6_Czech_v04.md"
t = SRC.read_text(encoding="utf-8")
edits = [
    ("Manuscript: `Manuscript_draft_v0.3.md`.", "Manuscript: `Manuscript_draft_v0.4.md`."),
    ("The fatal gap is the ESAW fatal standardised rate relative to the national fatal rate.",
     "The fatal gap is the ESAW fatal standardised rate relative to the national fatal rate and uses the published rounded rates (national 2.91, 1.62 and 1.47; ESAW 3.42, 2.04 and 2.14)."),
    ("ESAW fatal standardised rates come from hsw_mi01 (unit RT_SINC, severity FAT, NACE A+C-N, total age and sex); ESAW fatal totals were 78 (2023) and 70 (2024), of which A+C-N 70 and 67.",
     "ESAW fatal standardised rates come from hsw_mi01 (unit RT_SINC, severity FAT, NACE A+C-N, total age and sex); ESAW fatal totals were 78 (2023) and 70 (2024), of which A+C-N 70 and 67. Fatal gaps use the published rounded rates."),
]
for old, new in edits:
    assert t.count(old) == 1, old[:50]
    t = t.replace(old, new)
OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
