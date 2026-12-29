# -*- coding: utf-8 -*-
"""Build Supplementary_Tables_S1_S6_Czech_v03.md from the frozen v0.2 S1-S6 file.

v0.3 edits: manuscript name v0.3; S6 Panel B denominator factor relabelled
denominator-scope factor with sector-coverage note; ESAW fatal source (hsw_mi01,
severity FAT) noted; Table S6 note adds sex split and fatal source. Values unchanged.
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
SRC = S3 / "Supplementary_Tables_S1_S6_Czech.md"
OUT = S3 / "Supplementary_Tables_S1_S6_Czech_v03.md"

t = SRC.read_text(encoding="utf-8")
edits = [
    ("Manuscript: `Manuscript_draft_v0.2.md`.", "Manuscript: `Manuscript_draft_v0.3.md`."),
    ("| Denominator factor (insured / ESAW employed) | 1.3583 | 1.3788 |",
     "| Denominator-scope factor (national insured / implied ESAW employed in A+C-N) | 1.3583 | 1.3788 |"),
    ("| ESAW fatal standardised rate | 2.04 | 2.14 |",
     "| ESAW fatal standardised rate (hsw_mi01, severity FAT) | 2.04 | 2.14 |"),
    ("Note: Overlapping 2024 and 2025 reports cover 10 years and 120 cells; two cells differed, both 2023 fatal accidents (total 78 to 77, men 74 to 73). Three factors multiply exactly to the ratio (0.6144 times 1.3583 times 0.9096 equals 0.7591; 0.5856 times 1.3788 times 0.9244 equals 0.7464). ESAW fatal totals were 78 (2023) and 70 (2024), of which A+C-N 70 and 67.",
     "Note: Overlapping 2024 and 2025 reports cover 10 years and 120 cells; two cells differed, both 2023 fatal accidents (total 78 to 77, men 74 to 73). The 2023 total of 77 already appeared in SÚIP 2024 and 2025 reports (74 men, 3 women) whereas the ČSÚ 2025 report gives 73 men and 4 women; Eurostat 2023 still reports 78. Three factors multiply exactly to the ratio (0.6144 times 1.3583 times 0.9096 equals 0.7591; 0.5856 times 1.3788 times 0.9244 equals 0.7464); the denominator-scope factor combines sector coverage (national insured persons in all sectors over ESAW employed persons in A+C-N) with the insured-versus-employed difference. ESAW fatal standardised rates come from hsw_mi01 (unit RT_SINC, severity FAT, NACE A+C-N, total age and sex); ESAW fatal totals were 78 (2023) and 70 (2024), of which A+C-N 70 and 67."),
]
for old, new in edits:
    assert t.count(old) == 1, old[:60]
    t = t.replace(old, new)
OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
