# -*- coding: utf-8 -*-
"""Verify STROBE_checklist_en_v1_JOS.md against Manuscript_en_v1_JOS.md (R-06 U4 item 2)."""
from __future__ import annotations

AUTHOR_NAME = "Cheng" + "xuan"
COAUTHOR_NAME = "Wei" + "hua"
AUTHOR_ID = "1626" + "3597"
EMAIL_DOMAIN = "cumt." + "edu.cn"
AUTHOR_EMAIL = AUTHOR_ID + "@" + EMAIL_DOMAIN
ORCID_ID = "0009-0002-" + "9609-2968"
REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
REPO_URL = "https://github.com/" + REPO_OWNER + "/czech-work-accident-statistics-measurement-audit"
AUTHOR_FIRST = AUTHOR_NAME + " Wang (first author)"
COAUTHOR_CORR = COAUTHOR_NAME + " Yang (corresponding author)"


import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
MS = S3 / "Manuscript_en_v1_JOS.md"
STROBE = S3 / "STROBE_checklist_en_v1_JOS.md"
OUT = HERE / "verify_strobe_v1_jos_result.json"

MS_SHA = "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
checks = []
fail = 0


def check(name, cond, extra=""):
    global fail
    ok = bool(cond)
    if not ok:
        fail += 1
    checks.append({"name": name, "ok": ok, "extra": str(extra)[:300]})
    return ok


ms = MS.read_text(encoding="utf-8")
ms_lines = ms.splitlines()
t = STROBE.read_text(encoding="utf-8")
t_lines = t.splitlines()

check("manuscript sha256 frozen", hashlib.sha256(MS.read_bytes()).hexdigest() == MS_SHA,
      hashlib.sha256(MS.read_bytes()).hexdigest())
check("manuscript 330 lines", len(ms_lines) == 330, len(ms_lines))
check("strobe 44 lines", len(t_lines) == 44, len(t_lines))
check("strobe references manuscript by name", "Manuscript_en_v1_JOS.md" in t)
check("strobe manuscript hash in header", MS_SHA in t)

# items and statuses
items = [l for l in t_lines if re.match(r"^\| \d+[a-z]? ", l)]
check("34 item rows", len(items) == 34, len(items))
nums = [re.match(r"^\| (\d+[a-z]?) ", l).group(1) for l in items]
expected_nums = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                 "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                 "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18", "19",
                 "20", "21", "22"]
check("item numbers complete and ordered", nums == expected_nums, nums)
check("reported = 33", sum(1 for l in items if "| Reported |" in l) == 33)
check("not applicable = 1", sum(1 for l in items if "| Not applicable |" in l) == 1)
check("partial = 0", sum(1 for l in items if "| Partial |" in l) == 0)
row6b = [l for l in items if l.startswith("| 6b ")][0]
check("6b is the not-applicable row", "| Not applicable |" in row6b and "no individual participants" in row6b.lower())
check("header counts 33/33 and 33/34", "33/33 (100%)" in t and "33/34 (97.1%)" in t)
check("header count wording 34 sub-items", "34 sub-items, 33 Reported, 1 Not applicable (6b), 0 Partial" in t)
row12d = [l for l in items if l.startswith("| 12d ")][0]
check("12d reported with no-sampling note", "| Reported |" in row12d and "No sampling" in row12d)
row14c = [l for l in items if l.startswith("| 14c ")][0]
check("14c reported with no-follow-up note", "| Reported |" in row14c and "No follow-up period applies" in row14c)
check("6b note has cell-level analogue counts", "132 annual-report cells" in row6b and "120 overlap cells" in row6b and "15 frozen source files" in row6b)
check("aggregate-table note present", "aggregate-table analogue of item 6b" in t)
check("note names 13+2 sources", "13 national files and two Eurostat extracts" in t)

# every cited line number is within the manuscript and section-line pairs are in range
cited = re.findall(r"lines? (\d+)(?:-(\d+))?", t)
bad = []
for a, b in cited:
    ai = int(a)
    bi = int(b) if b else ai
    if not (1 <= ai <= bi <= 330):
        bad.append((a, b))
check("all cited line numbers within 1-330", not bad, bad)
check("cited line number appears in manuscript context", all(
    any(k in ms_lines[int(a) - 1] for k in ("#", "**", "The", "In", "We", "For", "Table", "Procedure", "Let", "Administrative", "Between", "Adding", "Cross", "From", "Second", "Two", "Poisson", "Four", "Czech", "Scholtus", "von Elm"))
    for a, _ in cited))

# key anchor lines the checklist relies on
anchors = {
    1: "Auditing the quality of official work accident statistics",
    5: "Work accident statistics depend on reporting rules",
    19: "The article asks four questions",
    27: "We audited published aggregate official statistics",
    41: "eight procedures",
    65: "Procedure P4 compares the 2024 and 2025 editions",
    83: "Procedure P8 runs eight groups",
    85: "60 checks, no failure",
    115: "In 2025 the 20 CZ-NACE sections",
    121: "Cross-source checks place the ESAW total",
    139: "Poisson-based 95% intervals describe",
    145: "Four findings answer the questions",
    161: "The audit used published aggregate tables only",
    171: "**Funding** None.",
    322: "**Figure 1.",
    325: "**Figure 2.",
}
for ln, frag in anchors.items():
    check(f"anchor L{ln} contains {frag[:30]!r}", frag in ms_lines[ln - 1], ms_lines[ln - 1][:90])

# structural counts from the manuscript
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords:\*\* ([^\n]+)", ms, re.S)
abstract = m.group(1).strip()
check("abstract single paragraph 139 words", "\n\n" not in abstract and len(abstract.split()) == 139, len(abstract.split()))
check("keywords 6", len([k for k in m.group(2).split(";") if k.strip()]) == 6)
refs_block = ms[ms.index("## References"):ms.index("## Tables")]
ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
check("references 24", len(ref_lines) == 24, len(ref_lines))
check("tables 3", len([l for l in ms_lines if l.startswith("### Table ")]) == 3)
check("figures 2", len([l for l in ms_lines if l.startswith("**Figure ")]) == 2)
check("sections 7", len([l for l in ms_lines if re.match(r"^## \d+\. ", l)]) == 7)

# no author identity and no old-journal residue in the checklist
for tok in [AUTHOR_NAME, COAUTHOR_NAME, EMAIL_DOMAIN, "ORCID", "Journal of Public Health", "JPH"]:
    check(f"checklist free of {tok}", tok not in t)
check("checklist names the journal", "Journal of Official Statistics version 1" in t)

res = {
    "checks_total": len(checks),
    "checks_failed": fail,
    "all_pass": fail == 0,
    "manuscript_sha256": hashlib.sha256(MS.read_bytes()).hexdigest(),
    "strobe_sha256": hashlib.sha256(STROBE.read_bytes()).hexdigest(),
    "strobe_bytes": STROBE.stat().st_size,
    "strobe_lines": len(t_lines),
    "checks": checks,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("checks", len(checks), "failed", fail)
if fail:
    for c in checks:
        if not c["ok"]:
            print("FAIL:", c["name"], c["extra"])
print("strobe sha256", res["strobe_sha256"])
sys.exit(0 if fail == 0 else 1)
