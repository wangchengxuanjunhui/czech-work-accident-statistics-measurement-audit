# -*- coding: utf-8 -*-
"""Verify STROBE_checklist_en_v1.2_JOS.md against Manuscript_en_v1.2_JOS.md (R-06 U4 item 12)."""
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
MS = S3 / "Manuscript_en_v1.2_JOS.md"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
STROBE = S3 / "STROBE_checklist_en_v1.2_JOS.md"
OUT = HERE / "verify_strobe_v1_2_jos_result.json"

MS_SHA = "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d"
V11_SHA = "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"
V1_SHA = "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"
V06_SHA = "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254"
checks = []
fail = 0


def check(name, cond, extra=""):
    global fail
    ok = bool(cond)
    if not ok:
        fail += 1
    checks.append({"name": name, "ok": ok, "extra": str(extra)[:300]})
    return ok


def wc_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*", s))


def plain(s: str) -> str:
    return "\n".join(l for l in s.splitlines() if not l.startswith("#"))


ms = MS.read_text(encoding="utf-8")
ms_lines = ms.splitlines()
t = STROBE.read_text(encoding="utf-8")
t_lines = t.splitlines()

check("manuscript v1.2 sha256 frozen", hashlib.sha256(MS.read_bytes()).hexdigest() == MS_SHA,
      hashlib.sha256(MS.read_bytes()).hexdigest())
check("v1.1 baseline unchanged", hashlib.sha256(V11.read_bytes()).hexdigest() == V11_SHA)
check("v1 baseline unchanged", hashlib.sha256(V1.read_bytes()).hexdigest() == V1_SHA)
check("v0.6 baseline unchanged", hashlib.sha256(V06.read_bytes()).hexdigest() == V06_SHA)
check("manuscript 330 lines", len(ms_lines) == 330, len(ms_lines))
check("strobe 44 lines", len(t_lines) == 44, len(t_lines))
check("strobe references manuscript by name", "Manuscript_en_v1.2_JOS.md" in t)
check("strobe manuscript hash in header", MS_SHA in t)
check("strobe old hashes absent", V11_SHA not in t and V1_SHA not in t)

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
check("6b note corrects source composition",
      "10 national files and three Eurostat ESAW extracts" in row6b and "two Eurostat benchmark extracts" in row6b and "13 national files" not in t)
check("aggregate-table note present", "aggregate-table analogue of item 6b" in t)
check("note names 13+2 sources", "13 official files" in t and "two Eurostat benchmark extracts" in t)
check("note records v1.2 structure counts",
      "139-word abstract" in t and "5,983-word main text" in t and "24 references" in t and "5 JOS self-cites" in t and "3 tables and 2 figures" in t)
check("note records references line 282", "References begin at line 282" in t)

# specific updated rows
def row(n):
    return [l for l in items if l.startswith(f"| {n} ")][0]

check("1b records 139-word abstract", "139 words" in row("1b") and "138 words" not in t)
check("1b records numerator and denominator wording", "numerator and denominator" in row("1b"))
check("1b records 13 official files and two benchmark extracts", "13 frozen official files and two Eurostat benchmark extracts" in row("1b"))
check("5 records 13 files and benchmark extracts", "13 official files frozen 29 December 2026" in row("5") and "two Eurostat benchmark extracts frozen 30 December 2026" in row("5"))
check("6a records P5 2023-2024 five-source scope and 2025 87 two-report comparison",
      "Procedure P5 compares 2023-2024 fatal counts across the five sources" in row("6a") and "2025 fatal count of 87 between the two 2025 national reports" in row("6a"))
check("9 records independent stage-2 script", "Independent stage-2 script" in row("9"))
check("14a updated results range", "Results (lines 91-139)" in row("14a"))
check("15 updated figure legend range", "lines 272-276" in row("15"))
check("16a updated results range", "Results (lines 91-139)" in row("16a"))
check("16c updated results range", "Results (lines 91-139)" in row("16c"))
check("17 records 2015 national fatal comparison",
      "2015 national fatal comparison (2.91 against 2.65, +9.81%)" in row("17"))
check("19 records LFS and fatal decomposition limits", "5.25% to 7.88% below LFS" in row("19") and "fatal gap not decomposed" in row("19"))
check("21 updated transfer wording", "producers of official statistics that publish aggregate tables from insurance-based registers" in row("21"))
check("22 declarations range 167-179", "lines 167-179" in row("22"))
check("stale values absent", "5,907" not in t and "138-word" not in t and "version 1.1)" not in t and "1749dcaa" not in t)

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
    any(k in ms_lines[int(a) - 1] for k in ("#", "**", "The", "In", "We", "For", "Table", "Procedure", "Let", "Administrative", "Between", "Adding", "Cross", "From", "Second", "Two", "Poisson", "Four", "Czech", "Balk", "von Elm", "Note", "Figure", "Title", "Abstract", "Work", "Ethics", "Funding", "Competing", "Data", "AI", "Author"))
    for a, _ in cited))

# key anchor lines the checklist relies on
anchors = {
    1: "Auditing the quality of official work accident statistics",
    5: "Work accident statistics depend on reporting rules",
    7: "Keywords: official statistics",
    19: "The article asks four questions",
    27: "We audited published aggregate official statistics",
    41: "eight procedures",
    65: "Procedure P4 compares the 2024 and 2025 editions",
    83: "Procedure P8 runs eight groups",
    85: "60 checks, no failure",
    115: "In 2025 the 20 CZ-NACE sections",
    121: "Cross-source checks place the ESAW total",
    123: "From 2015 to 2024 the ESAW standardised rate fell",
    131: "The fatal benchmark reverses the non-fatal pattern",
    139: "Poisson-based 95% intervals describe",
    145: "Four findings answer the questions",
    153: "The audit framework transfers to other producers of official statistics",
    161: "The audit used published aggregate tables only",
    167: "## 7. Declarations",
    169: "Ethics approval. This study used publicly available aggregate official statistics",
    171: "Funding. None.",
    173: "Competing interests. None declared.",
    175: "Data availability. All source files are publicly available official statistics",
    177: "AI use disclosure. Generative AI was used for language editing and code drafting",
    179: "Author contributions. The author designed the audit",
    272: "Figure 1. Czech work accident rates",
    275: "Figure 2. Czech national rates",
    282: "## References",
    330: "von Elm, E., D. G. Altman",
}
for ln, frag in anchors.items():
    check(f"anchor L{ln} contains {frag[:32]!r}", frag in ms_lines[ln - 1], ms_lines[ln - 1][:90])

# structural counts from the manuscript
m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", ms, re.S)
abstract = m.group(1).strip()
check("abstract single paragraph 139 words", "\n\n" not in abstract and len(abstract.split()) == 139, len(abstract.split()))
check("keywords 6", len([k for k in m.group(2).split(";") if k.strip()]) == 6)
refs_block = ms[ms.index("## References"):]
ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
check("references 24", len(ref_lines) == 24, len(ref_lines))
check("JOS self-cites 5", sum(1 for l in ref_lines if "*Journal of Official Statistics*" in l) == 5)
check("tables 3", len([l for l in ms_lines if l.startswith("### Table ")]) == 3)
check("figures 2", len([l for l in ms_lines if re.match(r"^Figure \d+\. ", l)]) == 2)
check("sections 7", len([l for l in ms_lines if re.match(r"^## \d+\. ", l)]) == 7)
body_start = ms.index("## 1. Introduction")
tables_pos = ms.index("## Tables")
refs_pos = ms.index("## References")
supp_pos = ms.index("### Supplementary material")
check("References last after Supplementary material", refs_pos > supp_pos > tables_pos > body_start, (tables_pos, supp_pos, refs_pos))
secs = {
    "introduction": plain(ms[ms.index("## 1. Introduction"):ms.index("## 2.")]),
    "data": plain(ms[ms.index("## 2. Data"):ms.index("## 3.")]),
    "methods": plain(ms[ms.index("## 3. Audit"):ms.index("## 4.")]),
    "results": plain(ms[ms.index("## 4. Results"):ms.index("## 5.")]),
    "discussion": plain(ms[ms.index("## 5. Discussion"):ms.index("## 6.")]),
    "conclusions": plain(ms[ms.index("## 6. Conclusions"):ms.index("## 7.")]),
}
sec_wc = {k: wc_words(v) for k, v in secs.items()}
main_total = sum(sec_wc.values())
check("main text 5,983 words", main_total == 5983, main_total)
check("section word counts", sec_wc == {"introduction": 790, "data": 435, "methods": 1165, "results": 2259, "discussion": 1140, "conclusions": 194}, sec_wc)

# v1.2 single-author and P2 fix presence in the manuscript
check("v1.2 single-author AI responsibility", "the author is responsible for the content" in ms)
check("v1.2 single-author contributions", "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript." in ms)
check("v1.2 dual-role wording absent", "the authors are responsible" not in ms and "The first author" not in ms and "The corresponding author" not in ms)
check("v1.2 bold labels absent", all(tok not in ms for tok in ["**Keywords", "**Ethics approval", "**Funding", "**Competing interests", "**Data availability", "**AI use disclosure", "**Author contributions"]))
check("v1.2 P2-1 edition/source agreement separated",
      "the two editions agree in 118 of 120 overlapping cells" in ms and "the five sources agree on the 2024 fatal count (70) but not on the 2023 fatal count" in ms)
check("v1.2 P2-2 P5 scope and 2025 fatal agreement",
      "Procedure P5 compares the fatal count for 2023-2024" in ms and "compares the 2025 fatal count of 87 between the ČSÚ 2025 and SÚIP 2025 reports" in ms and "85 men and 2 women" in ms)
check("v1.2 P2-4 904 rounds from 903.82", "903.82 rounded to 904" in ms)
check("v1.2 P2-5 ESAW total base", "of the ESAW total non-fatal count" in ms)
check("v1.2 P2-6 frozen manifest URL wording", "source URLs cited in the references or the frozen manifest (Supplementary Table S5)" in ms)
check("v1.2 P2-7 abstract numerator and denominator", "both rate definitions and numerator and denominator" in ms)
check("v1.2 P2-8 up to 15.5 percentage points", "up to 15.5 percentage points" in ms)
check("v1.2 P2-10 2015 fatal comparison", "2.91 against 2.65 (+9.81%) in 2015" in ms and "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | 9.81 | -22.49 | -30.00 |" in ms)
check("v1.2 P2-11 rounded-to-904 Results wording", "Recomputed rates for all years agree with the printed values within rounding precision; 903.82 rounded to 904" in ms)
check("v1.2 P2-12 population coverage and sector scope", "population coverage and sector scope" in ms)
check("v1.2 P2-14 illustrative prorated variant", "illustrative prorated variant" in ms)
check("v1.2 optional P1-2 stage-2 script wording", "independent stage-2 script" in ms)
check("v1.2 old wording absent",
      all(s not in ms for s in ["more than 14 percentage points", "270 checks", "dual denominators",
                                "The report summary cites an industry mean rate of 904 (figure 4.16), equal to",
                                "with non-A+C-N sections accounting for 9,649 and 10,835."]))

# no author identity and no old-journal residue in the checklist
for tok in [AUTHOR_NAME, COAUTHOR_NAME, EMAIL_DOMAIN, "ORCID", AUTHOR_ID, REPO_OWNER, "Journal of Public Health", "JPH"]:
    check(f"checklist free of {tok}", tok not in t)
check("checklist names the journal version 1.2", "Journal of Official Statistics version 1.2" in t)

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
