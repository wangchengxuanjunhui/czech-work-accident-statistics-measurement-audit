# -*- coding: utf-8 -*-
"""Build Supplementary_Tables_S1_S6_Czech.md from the frozen S1-S5 file plus
Table S6 (moved Table 3 of v0.1: cross-source comparisons and the ESAW gap)."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
S15 = S3 / "Supplementary_Tables_S1_S5_Czech.md"
MS01 = S3 / "Manuscript_draft_v0.1.md"
MS02 = S3 / "Manuscript_draft_v0.2.md"
OUT = S3 / "Supplementary_Tables_S1_S6_Czech.md"

s15 = S15.read_text(encoding="utf-8")
ms01 = MS01.read_text(encoding="utf-8")
ms02 = MS02.read_text(encoding="utf-8")

# extract Table 3 block from v0.1
a = ms01.index("### Table 3. Cross-source comparisons and the ESAW-national gap")
b = ms01.index("### Figure 1 legend")
t3 = ms01[a:b].strip()
assert t3.startswith("### Table 3.") and t3.endswith("A+C-N 70 and 67.")
s6 = t3.replace("### Table 3. Cross-source comparisons and the ESAW-national gap",
                "## Table S6. Cross-source comparisons and the ESAW-national gap", 1)

out = s15.replace("# Supplementary Tables S1-S5: Czech work accident statistics measurement audit, 2015-2025",
                  "# Supplementary Tables S1-S6: Czech work accident statistics measurement audit, 2015-2025", 1)
out = out.replace("Manuscript: `Manuscript_draft_v0.1.md`.", "Manuscript: `Manuscript_draft_v0.2.md`.")
assert out != s15
out = out.rstrip("\n") + "\n\n" + s6 + "\n"

OUT.write_text(out, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("lines", len(out.splitlines()))
assert "## Table S6." in out and "| Fatal gap (ESAW vs national) | +25.93% | +45.58% |" in out
assert "Manuscript_draft_v0.1.md" not in out and "Manuscript_draft_v0.2.md" in out
