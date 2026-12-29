# -*- coding: utf-8 -*-
"""Build Supplementary_Tables_S1_S6_Czech_v05.md from v04 (manuscript file pointer only)."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
SRC = S3 / "Supplementary_Tables_S1_S6_Czech_v04.md"
OUT = S3 / "Supplementary_Tables_S1_S6_Czech_v05.md"
t = SRC.read_text(encoding="utf-8")
old = "Manuscript: `Manuscript_draft_v0.4.md`."
new = "Manuscript: `Manuscript_draft_v0.5.md`."
assert t.count(old) == 1
t = t.replace(old, new)
OUT.write_text(t, encoding="utf-8", newline="\n")
print("wrote", OUT, "bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
