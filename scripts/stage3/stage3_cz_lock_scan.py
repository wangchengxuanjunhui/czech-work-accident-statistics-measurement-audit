# -*- coding: utf-8 -*-
"""round-027 candidate 3 Czech stage 3: submission-lock and ledger scan for dedup / target journal availability."""
import datetime
import hashlib
import json
import os
import re

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段3-B-捷克工作事故统计测量审计"))
LOCK = os.path.join(ROOT, "_ops", "submission-locks.json")
LEDGER = os.path.join(ROOT, "投稿台账.md")

with open(LOCK, encoding="utf-8") as f:
    lj = json.load(f)
locks = lj["locks"]
locked = [v for v in locks.values() if v.get("state") == "locked"]
released = [v for v in locks.values() if v.get("state") != "locked"]

kw = ["捷克", "Czech", "ČSÚ", "CSÚ", "ČSSZ", "DPN", "pracovní neschopnost", "26000425", "26000424"]

hits = []
for v in locks.values():
    blob = json.dumps(v, ensure_ascii=False)
    for k in kw:
        if k in blob:
            hits.append({"key": v.get("key"), "state": v.get("state"), "kw": k})
            break

with open(LEDGER, encoding="utf-8", errors="replace") as f:
    ledger_text = f.read()
ledger_lines = ledger_text.splitlines()
ledger_hits = []
for i, line in enumerate(ledger_lines, 1):
    for k in kw:
        if k in line:
            ledger_hits.append({"line": i, "kw": k, "text": line[:200]})
            break

locked_outlets = sorted({t.get("outlet", "") for v in locked for t in (v.get("targets") or {}).values() if t.get("outlet")})
all_outlets = sorted({t.get("outlet", "") for v in locks.values() for t in (v.get("targets") or {}).values() if t.get("outlet")})

res = {
    "scanned_at": datetime.datetime.now().isoformat(timespec="seconds"),
    "locks_file": LOCK,
    "locks_sha256_16": hashlib.sha256(open(LOCK, "rb").read()).hexdigest()[:16],
    "locks_updated": lj.get("updated"),
    "n_locks": len(locks),
    "n_locked": len(locked),
    "n_released": len(released),
    "keyword_hits_in_locks": hits,
    "ledger_file": LEDGER,
    "ledger_lines": len(ledger_lines),
    "ledger_sha256_16": hashlib.sha256(open(LEDGER, "rb").read()).hexdigest()[:16],
    "keyword_hits_in_ledger": ledger_hits,
    "locked_outlets": locked_outlets,
    "all_outlets": all_outlets,
}
with open(os.path.join(OUT_DIR, "stage3_cz_journal_lock_scan.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

print("locks", len(locks), "locked", len(locked), "released", len(released))
print("hits in locks", len(hits), "hits in ledger", len(ledger_hits))
print("locked outlets:", "; ".join(locked_outlets))

# stage 3 additions: candidate journal availability
cands = ["Journal of Public Health", "Epidemiology and Health", "Scandinavian Journal of Work", "Medicine (Baltimore)", "Occupational and Environmental Medicine", "BMJ Open", "Public Health Reports", "Frontiers in Public Health", "BMC Public Health", "Safety Science", "Journal of Safety Research", "Industrial Health"]
res2 = {}
for c in cands:
    rel = [v for v in locks.values() if any(c.lower() in (t.get("outlet","") or "").lower() for t in (v.get("targets") or {}).values())]
    res2[c] = {"n_total": len(rel), "locked": sum(1 for v in rel if v.get("state")=="locked"), "released": sum(1 for v in rel if v.get("state")!="locked")}
res["candidate_outlet_lock_status"] = res2
res["ledger_hits_for_candidates"] = {c: sum(1 for line in ledger_lines if c.lower() in line.lower()) for c in cands}
with open(os.path.join(OUT_DIR, "stage3_cz_journal_lock_scan.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("stage3 scan saved; candidate status:", res2)
print("ledger candidate hits:", res["ledger_hits_for_candidates"])
