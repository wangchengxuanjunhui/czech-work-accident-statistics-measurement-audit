# -*- coding: utf-8 -*-
from pathlib import Path

base = Path(__file__).resolve().parent
src = base / "verify_gate_a_proof_jos_v1.py"
dst = base / "verify_gate_a_proof_jos_v1_1.py"
t = src.read_text(encoding="utf-8")
reps = [
    ("R-06 JOS v1 Gate A proof", "R-06 JOS v1.1 Gate A proof"),
    ("Manuscript_en_v1_JOS.md", "Manuscript_en_v1.1_JOS.md"),
    ("GateA_proof_Manuscript_en_v1_JOS", "GateA_proof_Manuscript_en_v1.1_JOS"),
    ("gate_a_proof_jos_v1_meta.json", "gate_a_proof_jos_v1_1_meta.json"),
    ("verify_gate_a_proof_jos_v1_result.json", "verify_gate_a_proof_jos_v1_1_result.json"),
    ("b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6",
     "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"),
    ("b440a002...", "1749dcaa..."),
    ("PDF has 30 pages", "PDF has 32 pages"),
    ("npages == 30", "npages == 32"),
    ("line numbers 2..665 continuous (664 numbers)", "line numbers 2..677 continuous (676 numbers)"),
    ("range(2, 666)", "range(2, 678)"),
    ("Page X of 30", "Page X of 32"),
]
for a, b in reps:
    assert a in t, a
    t = t.replace(a, b)
dst.write_text(t, encoding="utf-8", newline="\n")
print("written", dst)
