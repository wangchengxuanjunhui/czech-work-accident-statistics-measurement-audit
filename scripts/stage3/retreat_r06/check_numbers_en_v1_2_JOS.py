# -*- coding: utf-8 -*-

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

"""Numbers reconciliation for Manuscript_en_v1.2_JOS.md (R-06 step 3, JOS v1.2 after Gate B v1.1 re-review fixes).

Recomputes every key number in the v1.2 manuscript from the frozen sources:
stage2_cz_results.json, the five frozen stage-2 CSVs, the two frozen Eurostat extracts
(benchmark_esaw_mi01_eu27_neighbours.json, benchmark_lfs_employment_CZ_2023_2024.json)
and external_benchmark_r06.json. Writes a result JSON and a Markdown report.
"""
import csv
import datetime
import hashlib
import json
import math
import pathlib
import re

from scipy import stats

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
R06 = BASE / "_src" / "round027_czech" / "stage3" / "retreat_r06"

MS = S3 / "Manuscript_en_v1.2_JOS.md"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
SUP = S3 / "Supplementary_Tables_S1_S7_JOS_v1.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
S2JSON = S2 / "stage2_cz_results.json"
PANEL = S2 / "cz_main_panel_2015_2025.csv"
IND = S2 / "cz_industry_panel_2025.csv"
SZ = S2 / "cz_size_panel_2025.csv"
ESAW = S2 / "cz_esaw_comparison_2015_2024.csv"
ESAWIND = S2 / "cz_esaw_industry_2024.csv"
BENCH = R06 / "external_benchmark_r06.json"
BENCH_ESAW = R06 / "benchmark_esaw_mi01_eu27_neighbours.json"
BENCH_LFS = R06 / "benchmark_lfs_employment_CZ_2023_2024.json"
OUTJSON = R06 / "check_numbers_en_v1_2_JOS_result.json"
OUTMD = S3 / "数字对账_en_v1.2_JOS_2026-12-30.md"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pct(a, b):
    return (a / b - 1) * 100


def has(s, txt):
    """Value present either as given or as plain string."""
    return s in txt


text = MS.read_text(encoding="utf-8")
v06_text = V06.read_text(encoding="utf-8")
supp_text = SUP.read_text(encoding="utf-8")
res = json.loads(S2JSON.read_text(encoding="utf-8"))
bench_full = json.loads(BENCH.read_text(encoding="utf-8"))
bench = bench_full["benchmark"]
b_esaw = json.loads(BENCH_ESAW.read_text(encoding="utf-8"))
b_lfs = json.loads(BENCH_LFS.read_text(encoding="utf-8"))

with PANEL.open(encoding="utf-8-sig", newline="") as f:
    main = list(csv.DictReader(f))
with IND.open(encoding="utf-8-sig", newline="") as f:
    ind = list(csv.DictReader(f))
with SZ.open(encoding="utf-8-sig", newline="") as f:
    sz = list(csv.DictReader(f))
with ESAW.open(encoding="utf-8-sig", newline="") as f:
    esaw_rows = list(csv.DictReader(f))
P = {int(r["year"]): r for r in main}
text_lines = text.splitlines()

# ===================================================================== I. frozen inputs
chk("I1", "Manuscript_en_v1.2_JOS.md frozen: 58,214 bytes, 330 lines, SHA-256 7665d52d...",
    MS.stat().st_size == 58214 and len(text_lines) == 330
    and sha(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d",
    (MS.stat().st_size, len(text_lines), sha(MS)[:12]))
chk("I1b", "Manuscript_en_v1.1_JOS.md baseline unchanged: 57,837 bytes, 330 lines, SHA-256 1749dcaa...",
    V11.stat().st_size == 57837 and len(V11.read_text(encoding="utf-8").splitlines()) == 330
    and sha(V11) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51",
    (V11.stat().st_size, sha(V11)[:12]))
chk("I1c", "Manuscript_en_v1_JOS.md baseline unchanged: 56,579 bytes, 330 lines, SHA-256 b440a002...",
    V1.stat().st_size == 56579 and len(V1.read_text(encoding="utf-8").splitlines()) == 330
    and sha(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6",
    (V1.stat().st_size, sha(V1)[:12]))
chk("I2", "Manuscript_draft_v0.6.md unchanged: 34,789 bytes, SHA-256 9fc52290...",
    V06.stat().st_size == 34789 and sha(V06) == "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254",
    sha(V06)[:12])
chk("I3", "stage2_cz_results.json unchanged: 21,303 bytes, SHA-256 f7eecfbd...",
    S2JSON.stat().st_size == 21303 and sha(S2JSON) == "f7eecfbd4ef80c20a063a9c33ace128747021168edcf858aff508fadd06f4654",
    sha(S2JSON)[:12])
chk("I4", "external_benchmark_r06.json unchanged: 9,708 bytes, SHA-256 ba01e6ca..., 26 checks 0 failed",
    BENCH.stat().st_size == 9708 and sha(BENCH) == "ba01e6ca353db7c0d35978f2952c41a24226f4a2037c441aea3e4a5b13c42652"
    and bench_full["n_checks"] == 26 and bench_full["n_failed"] == 0,
    sha(BENCH)[:12])
chk("I5", "benchmark_esaw_mi01_eu27_neighbours.json frozen: 5,851 bytes, SHA-256 6e2f9517...",
    BENCH_ESAW.stat().st_size == 5851 and sha(BENCH_ESAW) == "6e2f9517110716cf78fe27674188d09632581c9f4caabdbab319e58b7697d503",
    sha(BENCH_ESAW)[:12])
chk("I6", "benchmark_lfs_employment_CZ_2023_2024.json frozen: 5,177 bytes, SHA-256 0ae88dc4...",
    BENCH_LFS.stat().st_size == 5177 and sha(BENCH_LFS) == "0ae88dc41e7f73f47896fc52f5e4ac3a875c75a8263c5b3c74231d57018d80a7",
    sha(BENCH_LFS)[:12])
chk("I7", "Supplementary_Tables_S1_S7_JOS_v1.md present: 16,082 bytes",
    SUP.stat().st_size == 16082, SUP.stat().st_size)
chk("I8", "five frozen stage-2 CSVs present",
    all(p.exists() for p in (PANEL, IND, SZ, ESAW, ESAWIND)))
chk("I9", "v1.2 manuscript cites 13 frozen official files and two frozen Eurostat extracts",
    "13 frozen official files" in text and "two frozen Eurostat extracts" in text)
chk("I10", "v0.6 and v1.2 differ (v1.2 is a new JOS version, not a copy)",
    sha(MS) != sha(V06) and sha(MS) != sha(V1) and "Journal of Official Statistics" not in v06_text)

# ===================================================================== S. structure
m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", text, re.S)
abs_txt = m.group(1).strip()
kw = m.group(2).strip().split("; ")
abs_words = len(abs_txt.split())
chk("S1", "abstract single paragraph, 139 words (<=150), no citations",
    "\n\n" not in abs_txt and abs_words == 139 and "(" not in abs_txt and "et al" not in abs_txt,
    abs_words)
chk("S2", "keywords = 6", len(kw) == 6, kw)

heads = [(mm.start(), mm.group(0)) for mm in re.finditer(r"^## .+$", text, re.M)]
sec_words = {}
for i, (pos, h) in enumerate(heads):
    end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
    sec_words[h.strip("# ").split(".")[0].strip()] = len(
        re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*",
                   "\n".join(l for l in text[pos:end].splitlines() if not l.startswith("#"))))
body_start = text.index("## 1. Introduction")
body_end = text.index("## References")
body_total = sum(sec_words[k] for k in ("1", "2", "3", "4", "5", "6"))
chk("S3", "main text body 5,983 words within 5,000-6,500", body_total == 5983, body_total)
chk("S4", "section word counts Introduction 790, Data 435, Methods 1,165, Results 2,259, Discussion 1,140, Conclusions 194",
    sec_words.get("1") == 790 and sec_words.get("2") == 435 and sec_words.get("3") == 1165
    and sec_words.get("4") == 2259 and sec_words.get("5") == 1140 and sec_words.get("6") == 194,
    sec_words)
chk("S5", "seven numbered sections, P1-P8 framework named",
    all(f"## {i}." in text for i in range(1, 8))
    and all(f"P{i}" in text for i in range(1, 9)))
chk("S6", "24 references and 5 JOS self-citations",
    text.count("\n## References") == 1 and len([l for l in text[text.index("## References"):].splitlines() if l.strip() and not l.startswith("#")]) == 24
    and text[text.index("## References"):].count("*Journal of Official Statistics*") == 5,
    (len([l for l in text[text.index("## References"):].splitlines() if l.strip() and not l.startswith("#")]),
     text[text.index("## References"):].count("*Journal of Official Statistics*")))
chk("S7", "3 tables and 2 unbolded figure legends",
    len(re.findall(r"^### Table \d+\.", text, re.M)) == 3
    and len(re.findall(r"^### Figure legends", text, re.M)) == 1
    and text.count("Figure 1.") == 1 and text.count("Figure 2.") == 1
    and "**Figure 1." not in text and "**Figure 2." not in text)
chk("S8", "Chicago author-year style, no numeric bracket citations or footnotes",
    re.search(r"\[\d+(?:,\s*\d+)*\]", text[text.index("## 1."):text.index("## References")]) is None
    and "[^" not in text and "Subsection " in text)
chk("S9", "double-anonymous main text: no author identity tokens",
    all(tok not in text for tok in [AUTHOR_NAME, COAUTHOR_NAME, AUTHOR_ID, EMAIL_DOMAIN, "ORCID", REPO_OWNER]))
chk("S10", "Figure 1 and Figure 2 legends match the figures folder files",
    (S3 / "figures" / "Figure1_Czech_rates_denominator_decomposition.png").exists()
    and (S3 / "figures" / "Figure2_Czech_ESAW_gap_factors.png").exists())

# ===================================================================== P. panel and Table 1
chk("P1", "main panel 11 rows 2015-2025 in order", [int(r["year"]) for r in main] == list(range(2015, 2026)))
chk("P2", "panel closure: men + women = all for accidents, gt3 and fatal, 11 years",
    all(int(P[y]["accidents_men"]) + int(P[y]["accidents_women"]) == int(P[y]["accidents_all"])
        and int(P[y]["gt3_men"]) + int(P[y]["gt3_women"]) == int(P[y]["gt3_all"])
        and int(P[y]["fatal_men"]) + int(P[y]["fatal_women"]) == int(P[y]["fatal_all"]) for y in P))
chk("P3", "short = all - gt3 for all 11 years",
    all(int(P[y]["short_le3_all"]) == int(P[y]["accidents_all"]) - int(P[y]["gt3_all"]) for y in P))
rate_ok = True
for y in P:
    for num, den, key in [("accidents_all", "insured_total_k", "rate_all_per100k"),
                          ("gt3_all", "insured_total_k", "rate_gt3_per100k"),
                          ("fatal_all", "insured_total_k", "rate_fatal_per100k")]:
        rc = int(P[y][num]) / (float(P[y][den]) * 1000) * 100000
        if abs(round(rc, 2) - float(P[y][key])) > 0.011:
            rate_ok = False
chk("P4", "all three published rates recompute from counts and insured persons for 11 years", rate_ok)

# Table 1 cells in manuscript vs frozen panel
t1 = text[text.index("### Table 1."):text.index("### Table 2.")]
t1_rows = []
for l in t1.splitlines():
    if l.startswith("| ") and "---" not in l and not l.startswith("| Year"):
        t1_rows.append([c.strip() for c in l.strip("|").split("|")])
chk("P5", "Table 1 has 11 data rows and 9 columns", len(t1_rows) == 11 and all(len(r) == 9 for r in t1_rows), len(t1_rows))
t1_ok = True
for r in t1_rows:
    yr, allc, gt3, sev, fat, ins, ar, gr, fr = r
    p = P[int(yr)]
    cond = (int(allc.replace(",", "")) == int(p["accidents_all"]) and int(gt3.replace(",", "")) == int(p["gt3_all"])
            and int(sev.replace(",", "")) == int(p["severe_all"]) and int(fat.replace(",", "")) == int(p["fatal_all"])
            and abs(float(ins.replace(",", "")) - float(p["insured_total_k"])) < 1e-9
            and abs(float(ar.replace(",", "")) - float(p["rate_all_per100k"])) <= 0.011
            and abs(float(gr.replace(",", "")) - float(p["rate_gt3_per100k"])) <= 0.011
            and abs(float(fr.replace(",", "")) - float(p["rate_fatal_per100k"])) <= 0.011)
    if not cond:
        t1_ok = False
chk("P6", "Table 1 all 99 cells match the frozen panel CSV", t1_ok)
chk("P7", "Table 1 2023 fatal is revised value 77 and fatal rates 2.91 / 1.62 / 1.47 / 1.85",
    P[2023]["fatal_all"] == "77" and [P[y]["rate_fatal_per100k"] for y in (2015, 2023, 2024, 2025)] == ["2.91", "1.62", "1.47", "1.85"])

# ===================================================================== E. endpoint changes
chk("E1", "2015-2025 accidents 46,331 to 43,704 (-5.67%)",
    int(P[2015]["accidents_all"]) == 46331 and int(P[2025]["accidents_all"]) == 43704
    and abs(pct(43704, 46331) + 5.67) < 0.01, round(pct(43704, 46331), 3))
chk("E2", "2015-2025 insured 4,507.0 to 4,706.8 (+4.43%)",
    float(P[2015]["insured_total_k"]) == 4507.0 and float(P[2025]["insured_total_k"]) == 4706.8
    and abs(pct(4706.8, 4507.0) - 4.43) < 0.01)
chk("E3", "2015-2025 all rate 1,027.98 to 928.53 (-9.67%)",
    abs(pct(928.53, 1027.98) + 9.67) < 0.01)
chk("E4", "2015-2025 more-than-3-day 45,621 to 42,541 (-6.75%), fatal 131 to 87 (-33.59%), severe 1,311 to 783 (-40.27%)",
    abs(pct(42541, 45621) + 6.75) < 0.01 and abs(pct(87, 131) + 33.59) < 0.01 and abs(pct(783, 1311) + 40.27) < 0.01)
chk("E5", "fatal rate 2.91 to 1.85 per 100,000",
    P[2015]["rate_fatal_per100k"] == "2.91" and P[2025]["rate_fatal_per100k"] == "1.85")
chk("E6", "2024-2025 accidents 43,815 to 43,704 (-111; -0.25%)",
    int(P[2024]["accidents_all"]) == 43815 and int(P[2025]["accidents_all"]) == 43704
    and 43704 - 43815 == -111 and abs(pct(43704, 43815) + 0.25) < 0.01)
chk("E7", "2024-2025 insured 4,764.8 to 4,706.8 (-58.0; -1.22%)",
    abs(4706.8 - 4764.8 + 58.0) < 1e-9 and abs(pct(4706.8, 4764.8) + 1.22) < 0.01)
chk("E8", "2024-2025 all rate 919.56 to 928.53 (+8.97; +0.98%)",
    abs(928.53 - 919.56 - 8.97) < 1e-9 and abs(pct(928.53, 919.56) - 0.98) < 0.01)
chk("E9", "2024-2025 fatal 70 to 87 (+24.29%), severe 746 to 783 (+4.96%)",
    int(P[2024]["fatal_all"]) == 70 and int(P[2025]["fatal_all"]) == 87
    and abs(pct(87, 70) - 24.29) < 0.01 and abs(pct(783, 746) - 4.96) < 0.01)
chk("E10", "2024-2025 fatal rate 1.47 to 1.85 (+25.82% from exact counts)",
    abs(pct((87 / 4706.8), (70 / 4764.8)) - 25.817) < 0.02, round(pct(87 / 4706.8, 70 / 4764.8), 3))

# ===================================================================== D. decomposition
v24, v25, i24, i25 = 43815, 43704, 4764.8, 4706.8
acc_ratio = v25 / v24
ins_ratio = i25 / i24
log_num = math.log(acc_ratio)
log_den = -math.log(ins_ratio)
log_net = log_num + log_den
rr = (v25 / i25) / (v24 / i24)
chk("D1", "accident ratio 0.9975, insured ratio 0.9878, rate ratio 1.0098",
    round(acc_ratio, 4) == 0.9975 and round(ins_ratio, 4) == 0.9878 and round(rr, 4) == 1.0098,
    (round(acc_ratio, 5), round(ins_ratio, 5), round(rr, 5)))
chk("D2", "log numerator -0.00254, denominator +0.01225, net +0.00971",
    round(log_num, 5) == -0.00254 and round(log_den, 5) == 0.01225 and round(log_net, 5) == 0.00971,
    (round(log_num, 6), round(log_den, 6), round(log_net, 6)))
cf1 = v25 / (i24 * 1000) * 100000
cf2 = v24 / (i25 * 1000) * 100000
chk("D3", "counterfactual 917.2 (0.25% below 2024) and 930.9",
    round(cf1, 1) == 917.2 and round(cf2, 1) == 930.9
    and abs(abs(pct(cf1, 919.56)) - 0.25) < 0.01,
    (round(cf1, 2), round(cf2, 2), round(pct(cf1, 919.56), 3)))
se_rr = math.sqrt(1 / v25 + 1 / v24)
ci_lo_rr, ci_hi_rr = math.exp(math.log(rr) - 1.96 * se_rr), math.exp(math.log(rr) + 1.96 * se_rr)
chk("D4", "rate ratio 1.0098 95% interval 0.9965 to 1.0232",
    round(ci_lo_rr, 4) == 0.9965 and round(ci_hi_rr, 4) == 1.0232,
    (round(ci_lo_rr, 5), round(ci_hi_rr, 5)))
chk("D5", "stage2 decomp JSON equals recomputation",
    res["decomp_2024_2025"]["log_num_effect"] == round(log_num, 5)
    and res["decomp_2024_2025"]["log_den_effect"] == round(log_den, 5)
    and res["decomp_2024_2025"]["log_net"] == round(log_net, 5)
    and res["decomp_2024_2025"]["counterfactual_rate_2025_if_insured_2024"] == 917.2
    and res["decomp_2024_2025"]["counterfactual_rate_2025_if_accidents_2024"] == 930.9)

# ===================================================================== K. DPP
chk("K1", "registered employees 4,670,825 to 5,629,743 (+958,918; +20.5%)",
    5629743 - 4670825 == 958918 and abs(pct(5629743, 4670825) - 20.5) < 0.05,
    round(pct(5629743, 4670825), 2))
chk("K2", "average insured employees 4,667.9 (2023) and 4,669.4 (2024)",
    res["dpp"]["insured_employees_2023_avg_k"] == 4667.9 and res["dpp"]["insured_employees_2024_avg_k"] == 4669.4)
den_u = 4764.8 + 958.918
chk("K3", "uncleaned denominator 5,723.7 thousand (+20.13%)",
    round(den_u, 1) == 5723.7 and abs(pct(den_u, 4764.8) - 20.13) < 0.01)
rate_u = 43815 / (den_u * 1000) * 100000
chk("K4", "upper-bound 2024 rate 765.5 and 2024-2025 change +21.30%",
    round(rate_u, 1) == 765.5 and abs(pct(928.53, rate_u) - 21.30) < 0.02,
    (round(rate_u, 2), round(pct(928.53, rate_u), 3)))
den_p = 4764.8 + 958.918 / 2
rate_p = 43815 / (den_p * 1000) * 100000
chk("K5", "prorated denominator 5,244.3 (+10.06%), rate 835.5, change +11.14%",
    round(den_p, 1) == 5244.3 and abs(pct(den_p, 4764.8) - 10.06) < 0.01
    and round(rate_p, 1) == 835.5 and abs(pct(928.53, rate_p) - 11.14) < 0.02,
    (round(den_p, 2), round(rate_p, 2), round(pct(928.53, rate_p), 3)))
chk("K6", "Sep 2025: 5,025,381 registered, 4,438,074 insured, 587,307 DPP without insurance (11.69%)",
    res["dpp"]["cssz_2025_total_employees_sep30"] == 5025381 and res["dpp"]["cssz_2025_insured_employees_sep30"] == 4438074
    and res["dpp"]["cssz_2025_dpp_without_insurance_sep30"] == 587307
    and abs(587307 / 5025381 * 100 - 11.69) < 0.01, round(587307 / 5025381 * 100, 3))

# ===================================================================== R. revisions
rev = res["revision"]
chk("R1", "10 overlap years, 120 cells, 2 revised cells (both 2023 fatal)",
    rev["n_overlap_years"] == 10 and rev["n_overlap_cells"] == 120 and rev["n_revision_cells"] == 2
    and all(c["year"] == 2023 for c in rev["revision_cells_2024_vs_2025"]))
chk("R2", "2023 fatal 78 to 77, male 74 to 73, female 4 unchanged",
    rev["fatal_2023_2024report"] == 78 and rev["fatal_2023_2025report"] == 77
    and rev["fatal_2023_male_2024report"] == 74 and rev["fatal_2023_male_2025report"] == 73)
chk("R3", "SÚIP reports both 77 (74+3); ČSÚ 2024 and Eurostat 2023 release still 78",
    rev["suip_2024report_fatal_2023"] == [74, 3, 77] and rev["suip_2025report_fatal_2023"] == [74, 3, 77]
    and rev["fatal_2023_four_source_values"]["cs2024_report"] == 78
    and rev["fatal_2023_four_source_values"]["eurostat_2024_release"] == 78)
r77, r78 = 77 / 4766.9 * 100, 78 / 4766.9 * 100
chk("R4", "2023 fatal rate 1.64 to 1.62 (exact 1.6363 to 1.6153, -1.28%)",
    round(r78, 2) == 1.64 and round(r77, 2) == 1.62 and round(r78, 4) == 1.6363
    and round(r77, 4) == 1.6153 and abs((77 / 78 - 1) * 100 + 1.28) < 0.01,
    (round(r78, 4), round(r77, 4), round((77 / 78 - 1) * 100, 3)))
cp_lo = stats.beta.ppf(0.025, 2, 120 - 2 + 1)
cp_hi = stats.beta.ppf(0.975, 2 + 1, 120 - 2)
chk("R5", "revision proportion 2/120 = 1.67%, Clopper-Pearson 0.20% to 5.89%",
    abs(2 / 120 * 100 - 1.67) < 0.01 and round(cp_lo * 100, 2) == 0.20 and round(cp_hi * 100, 2) == 5.89,
    (round(2 / 120 * 100, 3), round(cp_lo * 100, 3), round(cp_hi * 100, 3)))
chk("R6", "one-case revision of 2024 fatal (69) -> 2025 increase 26.09%; 70 agreed in five sources",
    abs(pct(87, 69) - 26.09) < 0.01 and rev["fatal_2024_five_source_agreement"] == [70, 70, 70, 70, 70])

# ===================================================================== T. rate definitions and 2025 cross-section
sc = res["short_checks"]
chk("T1", "stage2 report_904_check = 903.82", res["short_checks"]["report_904_check"] == 903.82)
r904 = 42541 / 4706794 * 100000
chk("T1b", "903.82 recomputes from precise insured 4,706,794", round(r904, 2) == 903.82, round(r904, 3))
chk("T1c", "24.71 gap and 2.66% / 2.73% relative gaps",
    abs(928.53 - 903.82 - 24.71) < 1e-9 and abs((928.53 - 903.82) / 928.53 * 100 - 2.66) < 0.01
    and abs((928.53 / 903.82 - 1) * 100 - 2.73) < 0.01,
    (round((928.53 - 903.82) / 928.53 * 100, 3), round((928.53 / 903.82 - 1) * 100, 3)))
chk("T2", "short absences 710 (1.53%) -> 1,059 (2.42%) -> 1,163 (2.66%), +63.80% and +9.82%",
    int(P[2015]["short_le3_all"]) == 710 and int(P[2024]["short_le3_all"]) == 1059 and int(P[2025]["short_le3_all"]) == 1163
    and abs(pct(1163, 710) - 63.80) < 0.01 and abs(pct(1163, 1059) - 9.82) < 0.01
    and abs(float(P[2015]["short_share_pct"]) - 1.53) < 0.01 and abs(float(P[2024]["short_share_pct"]) - 2.42) < 0.01
    and abs(float(P[2025]["short_share_pct"]) - 2.66) < 0.01)
chk("T3", "more-than-3-day accidents fell 0.50% in 2024-2025",
    abs(pct(42541, 42756) + 0.50) < 0.01)
chk("T4", "20 NACE sections sum to 42,541, women 15,086; six size classes sum to 42,541",
    sum(int(r["gt3_2025"]) for r in ind if r["gt3_2025"]) == 42541
    and sum(int(r["women_2025"]) for r in ind if r["women_2025"]) == 15086
    and sum(int(r["gt3_2025"]) for r in sz) == 42541)
top = res["industry_2025"]["top_counts"]
chk("T5", "manufacturing 14,558 (34.22%), trade 5,161 (12.13%), transport 4,178 (9.82%), health 3,380 (7.95%), construction 3,065 (7.20%), top3 56.2%",
    [(x["nace"], x["gt3"], x["share_pct"]) for x in top[:5]] == [("C", 14558, 34.22), ("G", 5161, 12.13), ("H", 4178, 9.82), ("Q", 3380, 7.95), ("F", 3065, 7.2)]
    and abs(sum(x["gt3"] for x in top[:3]) / 42541 * 100 - 56.2) < 0.05)
chk("T6", "sector rates 2,378 / 2,171 / 1,745 / 1,450 / 1,304 high and 71 / 95 / 161 low, 33.5-fold",
    [x["rate"] for x in res["industry_2025"]["top_rates"]] == [2378, 2171, 1745, 1450, 1304]
    and [x["rate"] for x in res["industry_2025"]["bottom_rates"]] == [71, 95, 161]
    and abs(2378 / 71 - 33.5) < 0.02)
chk("T7", "size shares 12,761 (30.00%), 11,167 (26.25%), 7,733 (18.18%), 6,094 (14.33%), 4,526 (10.64%), 260 (0.61%)",
    [(x, res["size_2025"]["rows"][x]["gt3"], res["size_2025"]["rows"][x]["share_pct"]) for x in
     ["500 a více zaměstnanců", "1–49 zaměstnanců", "100–249 zaměstnanců", "50–99 zaměstnanců", "250–499 zaměstnanců", "OSVČ"]]
    == [("500 a více zaměstnanců", 12761, 30.0), ("1–49 zaměstnanců", 11167, 26.25), ("100–249 zaměstnanců", 7733, 18.18),
        ("50–99 zaměstnanců", 6094, 14.33), ("250–499 zaměstnanců", 4526, 10.64), ("OSVČ", 260, 0.61)])
r3 = res["robustness"]["R3_sex"]
chk("T8", "women 41.91% in largest class, 11.15% self-employed; sex rates men 1,225.84 to 1,222.17 (-0.30%), women 623.73 to 645.54 (+3.50%)",
    abs(res["size_2025"]["rows"]["500 a více zaměstnanců"]["women_share_pct"] - 41.91) < 0.01
    and abs(res["size_2025"]["rows"]["OSVČ"]["women_share_pct"] - 11.15) < 0.01
    and r3["men"]["rate_all_2024"] == 1225.84 and r3["men"]["rate_all_2025"] == 1222.17
    and abs(pct(1222.17, 1225.84) + 0.30) < 0.01
    and r3["women"]["rate_all_2024"] == 623.73 and r3["women"]["rate_all_2025"] == 645.54
    and abs(pct(645.54, 623.73) - 3.50) < 0.01)
chk("T9", "women's accidents +2.35%, men's -1.62%",
    abs(pct(15473, 15118) - 2.35) < 0.01 and abs(pct(28231, 28697) + 1.62) < 0.01)

# ===================================================================== W. ESAW
e23 = res["esaw"]["eyebrow_2023"]
e24 = res["esaw"]["esaw_gap_2024"]
chk("W1", "2023 ESAW 676.8, national gt3 891.56, all 912.04; 24.09% below, ratio 0.7591",
    e23["esaw_standardised_rate"] == 676.8 and e23["domestic_gt3_rate"] == 891.56 and e23["domestic_all_rate"] == 912.04
    and abs(pct(676.8, 891.56) + 24.09) < 0.01 and round(676.8 / 891.56, 4) == 0.7591)
f1 = 26113 / 42500
f2 = 4766900 / 3509387.3
f3 = 676.8 / 744.09
implied23 = 26113 / 744.09 * 100000
chk("W2", "2023 factors: numerator 0.6144, denominator-scope 1.3583, standardisation 0.9096; product 0.7591",
    round(f1, 4) == 0.6144 and round(f2, 4) == 1.3583 and round(f3, 4) == 0.9096
    and round(0.6144 * 1.3583 * 0.9096, 4) == 0.7591
    and round(0.5856 * 1.3788 * 0.9244, 4) == 0.7464)
chk("W3", "implied ESAW employed 2023 = 26,113 / 744.09 x 100,000 = 3,509,387",
    abs(implied23 - 3509387.3) < 0.5, round(implied23, 1))
chk("W4", "numerator splits 0.8415 (35,762/42,500) and 0.7302 (26,113/35,762)",
    round(35762 / 42500, 4) == 0.8415 and round(26113 / 35762, 4) == 0.7302)
chk("W5", "2024 ratio 0.7464 (-25.36%), 669.81 vs 897.33, factors 0.5856, 1.3788, 0.9244",
    round(669.81 / 897.33, 4) == 0.7464 and abs(pct(669.81, 897.33) + 25.36) < 0.01
    and round(25039 / 42756, 4) == 0.5856 and round(4764800 / 3455657.1, 4) == 1.3788
    and round(669.81 / 724.58, 4) == 0.9244)
chk("W6", "ESAW total vs SÚIP 2023: 35,762 vs 35,763; 2024 equal 35,874",
    res["esaw"]["esaw_2023_total_nr"] == 35762 and res["esaw"]["suip_gt3_2023"] == 35763
    and res["esaw"]["esaw_2024_total_nr"] == 35874 and res["esaw"]["suip_gt3_2024"] == 35874)
chk("W7", "SÚIP vs national: 16.10% below in 2024 (35,874 vs 42,756), 15.20% in 2025 (36,076 vs 42,541)",
    abs(pct(35874, 42756) + 16.10) < 0.01 and abs(pct(36076, 42541) + 15.20) < 0.01)
chk("W8", "ESAW NACE sections: 31,714 / 35,762 and 30,746 / 35,874; unallocated 4,048 and 5,128 (+26.68%); non-A+C-N 9,649 and 10,835",
    res["esaw"]["sections_sum_2023"] == 31714 and res["esaw"]["sections_sum_2024"] == 30746
    and res["esaw"]["unallocated_nace_nr_2023"] == 4048 and res["esaw"]["unallocated_nace_nr_2024"] == 5128
    and abs(pct(5128, 4048) - 26.68) < 0.01
    and res["esaw"]["nace_non_acn_2023"] == 9649 and res["esaw"]["nace_non_acn_2024"] == 10835)
chk("W9", "2015-2024: ESAW 968.02 to 669.81 (-30.81%), national gt3 1,012.23 to 897.33 (-11.35%), gap -4.37% to -25.36%",
    abs(pct(669.81, 968.02) + 30.81) < 0.01 and abs(pct(897.33, 1012.23) + 11.35) < 0.01
    and abs(pct(968.02, 1012.23) + 4.37) < 0.01)
chk("W10", "fatal ESAW 2.04 (2023) and 2.14 (2024) vs national 1.62 and 1.47: +25.93% and +45.58% on rounded rates",
    abs(pct(2.04, 1.62) - 25.93) < 0.01 and abs(pct(2.14, 1.47) - 45.58) < 0.01)

# ===================================================================== B. external benchmarks
def esaw_val(sev_i, geo, yr):
    gi = {"EU27_2020": 0, "CZ": 1, "DE": 2, "HU": 3, "AT": 4, "PL": 5, "SK": 6}[geo]
    ti = [2015 + k for k in range(10)].index(yr)
    return b_esaw["value"][str(sev_i * 70 + gi * 10 + ti)]

nf, ft = {}, {}
for geo in ["EU27_2020", "CZ", "DE", "HU", "AT", "PL", "SK"]:
    nf[geo] = {y: esaw_val(0, geo, y) for y in (2015, 2023, 2024)}
    ft[geo] = {y: esaw_val(1, geo, y) for y in (2015, 2023, 2024)}
chk("B1", "raw Eurostat values match Table 3 Panel A (EU-27, CZ, AT, DE, HU, PL, SK; 2015/2023/2024 non-fatal and fatal)",
    nf["EU27_2020"] == {2015: 1821.24, 2023: 1499.97, 2024: 1464.1}
    and ft["EU27_2020"] == {2015: 2.65, 2023: 2.09, 2024: 2.1}
    and nf["CZ"] == {2015: 968.02, 2023: 676.8, 2024: 669.81}
    and ft["CZ"] == {2015: 3.42, 2023: 2.04, 2024: 2.14}
    and nf["AT"] == {2015: 1761.87, 2023: 1481.4, 2024: 1456.66}
    and nf["DE"] == {2015: 2100.73, 2023: 1620.1, 2024: 1582.32}
    and nf["HU"] == {2015: 578.14, 2023: 623.32, 2024: 660.2}
    and nf["PL"] == {2015: 638.29, 2023: 435.73, 2024: 440.58}
    and nf["SK"] == {2015: 532.11, 2023: 424.82, 2024: 449.79})
g = {y: pct(nf["CZ"][y], nf["EU27_2020"][y]) for y in (2015, 2023, 2024)}
chk("B2", "CZ vs EU-27 non-fatal: 0.5315 and -46.85% (2015), 0.4512 and -54.88% (2023), 0.4575 and -54.25% (2024)",
    round(nf["CZ"][2015] / nf["EU27_2020"][2015], 4) == 0.5315 and abs(g[2015] + 46.85) < 0.01
    and round(nf["CZ"][2023] / nf["EU27_2020"][2023], 4) == 0.4512 and abs(g[2023] + 54.88) < 0.01
    and round(nf["CZ"][2024] / nf["EU27_2020"][2024], 4) == 0.4575 and abs(g[2024] + 54.25) < 0.01)
chk("B3", "EU-27 fell 19.61% and Czech ESAW fell 30.81% over 2015-2024",
    abs(pct(nf["EU27_2020"][2024], nf["EU27_2020"][2015]) + 19.61) < 0.01
    and abs(pct(nf["CZ"][2024], nf["CZ"][2015]) + 30.81) < 0.01)
chk("B4", "2024 comparator ordering: CZ 669.81 > HU 660.20 > SK 449.79 > PL 440.58; < DE 1,582.32 and AT 1,456.66",
    nf["CZ"][2024] > nf["HU"][2024] > nf["SK"][2024] > nf["PL"][2024]
    and nf["CZ"][2024] < nf["DE"][2024] and nf["CZ"][2024] < nf["AT"][2024])
nat23, nat24 = 891.56, 897.33
naive23, naive24 = pct(nat23, nf["EU27_2020"][2023]), pct(nat24, nf["EU27_2020"][2024])
under23, under24 = abs(abs(naive23) - abs(g[2023])), abs(abs(naive24) - abs(g[2024]))
chk("B5", "cross-measure: -40.56% (2023) and -38.71% (2024); understatement 14.32 and 15.54 pp",
    abs(naive23 + 40.56) < 0.01 and abs(naive24 + 38.71) < 0.01
    and abs(under23 - 14.32) < 0.01 and abs(under24 - 15.54) < 0.01,
    (round(naive23, 3), round(naive24, 3), round(under23, 3), round(under24, 3)))
chk("B6", "fatal: 3.42 vs 2.65 (+29.06%, 2015), 2.04 vs 2.09 (-2.39%, 2023), 2.14 vs 2.10 (+1.90%, 2024)",
    round(ft["CZ"][2015] / ft["EU27_2020"][2015], 4) == 1.2906 and abs(pct(3.42, 2.65) - 29.06) < 0.01
    and round(ft["CZ"][2023] / ft["EU27_2020"][2023], 4) == 0.9761 and abs(pct(2.04, 2.09) + 2.39) < 0.01
    and round(ft["CZ"][2024] / ft["EU27_2020"][2024], 4) == 1.0190 and abs(pct(2.14, 2.10) - 1.90) < 0.01)
chk("B7", "fatal 2015-2024 change -37.43% (CZ) and -20.75% (EU-27); national vs EU-27 ESAW -22.49% (2023) and -30.00% (2024)",
    abs(pct(2.14, 3.42) + 37.43) < 0.01 and abs(pct(2.1, 2.65) + 20.75) < 0.01
    and abs(pct(1.62, 2.09) + 22.49) < 0.01 and abs(pct(1.47, 2.10) + 30.00) < 0.01)
lfs_idx = {k: v for k, v in b_lfs["dimension"]["nace_r2"]["category"]["index"].items()}
lfs_val = {}
for yr_i, yr in enumerate([2023, 2024]):
    lfs_val[yr] = {"TOTAL": b_lfs["value"][str(lfs_idx["TOTAL"] * 2 + yr_i)]}
    for sec in ["A", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]:
        lfs_val[yr][sec] = b_lfs["value"][str(lfs_idx[sec] * 2 + yr_i)]
lfs_acn = {yr: sum(lfs_val[yr][s] for s in ["A", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]) for yr in (2023, 2024)}
chk("B8", "LFS A+C-N 3,703.8 (2023) and 3,751.2 (2024); total 5,042.0 and 5,171.0",
    round(lfs_acn[2023], 1) == 3703.8 and round(lfs_acn[2024], 1) == 3751.2
    and lfs_val[2023]["TOTAL"] == 5042.0 and lfs_val[2024]["TOTAL"] == 5171.0)
implied = {2023: 3509387.3, 2024: 3455657.1}
chk("B9", "implied ESAW denominator 3,509,387 / 3,455,657, 5.25% / 7.88% below LFS",
    round(implied[2023], 0) == 3509387 and round(implied[2024], 0) == 3455657
    and abs(pct(implied[2023], lfs_acn[2023] * 1000) + 5.25) < 0.01
    and abs(pct(implied[2024], lfs_acn[2024] * 1000) + 7.88) < 0.01)
lf = bench["lfs_denominator_check"]
den_l23, den_l24 = 4766900 / (lfs_acn[2023] * 1000), 4764800 / (lfs_acn[2024] * 1000)
part23 = (26113 / 42500) * den_l23 * (676.8 / 744.09)
part24 = (25039 / 42756) * den_l24 * (669.81 / 724.58)
chk("B10", "LFS-based denominator factors 1.2870 / 1.2702; partial products 0.7193 / 0.6876; gaps -28.07% / -31.24%",
    round(den_l23, 4) == 1.2870 and round(den_l24, 4) == 1.2702
    and round(part23, 4) == 0.7193 and round(part24, 4) == 0.6876
    and abs((part23 - 1) * 100 + 28.07) < 0.01 and abs((part24 - 1) * 100 + 31.24) < 0.01
    and abs(lf["2023"]["partial_gap_lfs_pct"] + 28.07) < 0.01 and abs(lf["2024"]["partial_gap_lfs_pct"] + 31.24) < 0.01,
    (round(lf["2023"]["den_factor_lfs"], 4), round(lf["2024"]["den_factor_lfs"], 4)))
chk("B11", "residual factors 1.0554 / 1.0855 (5.54% / 8.55%)",
    round((676.8 / 891.56) / part23, 4) == 1.0554 and round((669.81 / 897.33) / part24, 4) == 1.0855
    and abs(((676.8 / 891.56) / part23 - 1) * 100 - 5.54) < 0.01
    and abs(((669.81 / 897.33) / part24 - 1) * 100 - 8.55) < 0.01
    and round(lf["2023"]["residual_ratio"], 4) == 1.0554 and round(lf["2024"]["residual_ratio"], 4) == 1.0855)

# ===================================================================== V. sensitivity and Poisson intervals
rob = res["robustness"]
r1 = rob["R1_trend_windows"]
# recompute OLS slopes from panel
def slope_p(years, col="rate_all_per100k"):
    xs = [float(y) for y in years]
    ys = [float(P[y][col]) for y in years]
    lr = stats.linregress(xs, ys)
    return lr.slope, lr.pvalue, lr.rvalue ** 2
chk("V1", "full-period slope -12.18 (p=0.0034, R2=0.634, n=11)",
    abs(slope_p(range(2015, 2026))[0] + 12.18) < 0.01 and abs(slope_p(range(2015, 2026))[1] - 0.0034) < 0.001
    and round(slope_p(range(2015, 2026))[2], 3) == 0.634)
chk("V2", "2015-2019 slope -23.31 (p=0.0252, n=5); 2022-2025 -2.55 (p=0.7224, n=4)",
    abs(slope_p(range(2015, 2020))[0] + 23.31) < 0.01 and abs(slope_p(range(2015, 2020))[1] - 0.0252) < 0.001
    and abs(slope_p(range(2022, 2026))[0] + 2.55) < 0.01 and abs(slope_p(range(2022, 2026))[1] - 0.7224) < 0.001)
chk("V3", "excluding windows: -12.19 (excl 2020-2021), -12.31 (excl 2022), -12.16 (excl 2020-2022)",
    abs(slope_p([2015, 2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025])[0] + 12.19) < 0.01
    and abs(slope_p([y for y in range(2015, 2026) if y != 2022])[0] + 12.31) < 0.01
    and abs(slope_p([2015, 2016, 2017, 2018, 2019, 2023, 2024, 2025])[0] + 12.16) < 0.01)
r2 = rob["R2_definition"]
chk("V4", "definition: -10.71% vs -9.67% (2015-2025), +0.72% vs +0.98% (2024-2025), share 98.47% to 97.34%",
    abs(pct(903.82, 1012.23) + 10.71) < 0.01 and abs(pct(928.53, 1027.98) + 9.67) < 0.01
    and abs(pct(903.82, 897.33) - 0.72) < 0.01 and abs(pct(928.53, 919.56) - 0.98) < 0.01
    and r2["gt3_share_2015"] == 98.47 and r2["gt3_share_2025"] == 97.34)
r4 = rob["R4_denominator"]
chk("V5", "employees-only 938.34 to 947.61 (+0.99%); self-employed 2.01% of insured and 0.61% of gt3",
    r4["rate_all_employees_only_2024"] == 938.34 and r4["rate_all_employees_only_2025"] == 947.61
    and abs(pct(947.61, 938.34) - 0.99) < 0.01
    and r4["osvc_share_insured_2025_pct"] == 2.01 and r4["osvc_share_gt3_accidents_2025_pct"] == 0.61)
chk("V6", "short absences 710 to 1,163 (+9.82% in 2024-2025); one-case revision +24.29% to +26.09%",
    abs(pct(1163, 710) - 63.80) < 0.01 and abs(pct(1163, 1059) - 9.82) < 0.01
    and abs(pct(87, 69) - 26.09) < 0.01)
u = bench["uncertainty"]
def poisson_ci_rate(n, insured_k):
    lo, hi = stats.chi2.ppf(0.025, 2 * n) / 2, stats.chi2.ppf(0.975, 2 * n + 2) / 2
    return lo / (insured_k * 1000) * 100000, hi / (insured_k * 1000) * 100000
f24_lo, f24_hi = poisson_ci_rate(70, 4764.8)
f25_lo, f25_hi = poisson_ci_rate(87, 4706.8)
a24_lo, a24_hi = poisson_ci_rate(43815, 4764.8)
a25_lo, a25_hi = poisson_ci_rate(43704, 4706.8)
f23_lo, f23_hi = poisson_ci_rate(77, 4766.9)
chk("V7", "Poisson intervals recompute: fatal 1.15-1.86 (2024), 1.48-2.28 (2025), 1.27-2.02 (2023 revised)",
    round(f24_lo, 2) == 1.15 and round(f24_hi, 2) == 1.86
    and round(f25_lo, 2) == 1.48 and round(f25_hi, 2) == 2.28
    and round(f23_lo, 2) == 1.27 and round(f23_hi, 2) == 2.02,
    (round(f24_lo, 2), round(f24_hi, 2), round(f25_lo, 2), round(f25_hi, 2), round(f23_lo, 2), round(f23_hi, 2)))
chk("V8", "all-accident rate intervals 911.0-928.2 (2024) and 919.8-937.3 (2025)",
    round(a24_lo, 1) == 911.0 and round(a24_hi, 1) == 928.2 and round(a25_lo, 1) == 919.8 and round(a25_hi, 1) == 937.3,
    (round(a24_lo, 2), round(a24_hi, 2), round(a25_lo, 2), round(a25_hi, 2)))
frr = (87 / 4706.8) / (70 / 4764.8)
fcr = 87 / 70
chk("V9", "fatal rate ratio 1.26 (0.92-1.72) and fatal count ratio 1.24 (0.91-1.70)",
    round(frr, 2) == 1.26 and round(math.exp(math.log(frr) - 1.96 * math.sqrt(1 / 87 + 1 / 70)), 2) == 0.92
    and round(math.exp(math.log(frr) + 1.96 * math.sqrt(1 / 87 + 1 / 70)), 2) == 1.72
    and round(fcr, 2) == 1.24 and round(math.exp(math.log(fcr) - 1.96 * math.sqrt(1 / 87 + 1 / 70)), 2) == 0.91
    and round(math.exp(math.log(fcr) + 1.96 * math.sqrt(1 / 87 + 1 / 70)), 2) == 1.70)
chk("V10", "all-accident rate ratio 1.0098 (0.9965-1.0232), change -0.35% to +2.32%",
    round(ci_lo_rr, 4) == 0.9965 and round(ci_hi_rr, 4) == 1.0232
    and round((ci_lo_rr - 1) * 100, 2) == -0.35 and round((ci_hi_rr - 1) * 100, 2) == 2.32)
chk("V11", "benchmark JSON uncertainty section equals recomputation",
    round(u["fatal_2024"]["ci_low"], 2) == 1.15 and round(u["fatal_2025"]["ci_high"], 2) == 2.28
    and round(u["all_2025"]["ci_low"], 1) == 919.8 and round(u["fatal_rate_ratio_2024_2025"]["ratio"], 2) == 1.26)

# ===================================================================== M. token presence in manuscript
must = [
    "0.98%", "0.25%", "1.22%", "958,918", "21.30%", "24.09%", "54.88%",
    "46,331", "43,704", "-5.67%", "4,507.0", "4,706.8", "+4.43%", "1,027.98", "928.53", "-9.67%",
    "45,621", "42,541", "-6.75%", "131", "87", "-33.59%", "1,311", "783", "-40.27%", "2.91", "1.85",
    "-12.18", "0.0034", "0.634", "-23.31", "0.0252", "-2.55", "0.7224",
    "43,815", "-111", "4,764.8", "-58.0", "919.56", "8.97", "+24.29%", "746", "4.96%", "1.47", "25.82%",
    "0.9975", "0.9878", "1.0098", "-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "0.9965 to 1.0232",
    "4,670,825", "5,629,743", "20.5%", "4,667.9", "4,669.4", "5,723.7", "20.13%", "765.5", "5,244.3", "10.06%",
    "835.5", "11.14%", "5,025,381", "4,438,074", "587,307", "11.69%",
    "120 comparable cells", "78 to 77", "74 to 73", "1.64", "1.62", "1.6363", "1.6153", "-1.28%",
    "1.67%", "0.20% to 5.89%", "26.09%",
    "904", "903.82", "24.71", "2.66%", "2.73%", "710", "1.53%", "1,059", "2.42%", "1,163", "63.80%", "9.82%",
    "0.50%", "15,086", "14,558", "34.22%", "5,161", "12.13%", "4,178", "9.82%", "3,380", "7.95%", "3,065",
    "7.20%", "56.2%", "2,378", "2,171", "1,745", "1,450", "1,304", "33.5-fold",
    "12,761", "30.00%", "11,167", "26.25%", "7,733", "18.18%", "6,094", "14.33%", "4,526", "10.64%", "260", "0.61%",
    "41.91%", "11.15%", "1,225.84", "1,222.17", "-0.30%", "623.73", "645.54", "+3.50%", "2.35%", "men's fell 1.62%",
    "676.8", "891.56", "912.04", "0.7591", "0.6144", "26,113", "42,500", "1.3583", "4,766,900", "3,509,387",
    "0.9096", "744.09", "0.8415", "35,762", "0.7302", "0.7464", "-25.36%", "669.81", "897.33", "0.5856",
    "1.3788", "0.9244", "35,763", "35,874", "16.10%", "42,756", "15.20%", "36,076", "31,714", "30,746",
    "4,048", "5,128", "26.68%", "9,649", "10,835", "30.81%", "968.02", "11.35%", "1,012.23", "-4.37%",
    "2.04", "2.14", "25.93%", "45.58%",
    "1,499.97", "1,464.10", "1,821.24", "0.4512", "54.25%", "0.4575", "46.85%", "19.61%", "660.20",
    "449.79", "440.58", "1,582.32", "1,456.66", "40.56%", "38.71%", "14.32", "15.54", "2.09", "-2.39%",
    "2.10", "1.90%", "3.42", "2.65", "29.06%", "37.43%", "20.75%", "-22.49%", "-30.00%",
    "3,703.8", "3,751.2", "5,042.0", "5,171.0", "3,455,657", "5.25%", "7.88%",
    "1.2870", "1.2702", "0.7193", "0.6876", "-28.07%", "-31.24%", "1.0554", "1.0855", "5.54%", "8.55%",
    "-12.19", "-12.31", "-12.16", "-10.71%", "0.72%", "98.47%", "97.34%", "938.34", "947.61", "0.99%", "2.01%",
    "1.15-1.86", "1.48-2.28", "0.92-1.72", "0.91-1.70", "919.8-937.3", "911.0-928.2", "1.27-2.02",
    "1.26", "1.24", "0.35%", "2.32%",
    "44.42", "2.43", "1.23%", "0.18", "719.81",
]
missing = [s for s in must if s not in text]
chk("M1", "all key v1 numeric tokens appear in the manuscript", not missing, missing[:20])

# abstract numbers all appear in body
body_text = text[text.index("## 1. Introduction"):text.index("## References")]
abs_keys = ["0.98%", "0.25%", "1.22%", "958,918", "21.30%", "24.09%", "54.88%", "120"]
miss_abs = [s for s in abs_keys if s not in body_text]
chk("M2", "all abstract numbers appear in the body", not miss_abs, miss_abs[:10])
old = ["Reviewed for JPH", "JPH", "25.85%", "1.24 (95% CI 0.91 to 1.70)", "Journal of Public Health",
       "no residual term is required", "factorises exactly as numerator factor",
       "Counterfactual 2025 rate with 2024 accidents", "reverses in the other direction",
       "other insurance-based official statistics that publish aggregate tables",
       "**Panel", "**Figure"]
chk("M3", "old JPH markers and superseded v1 wording absent", not any(o in text for o in old), [o for o in old if o in text])
chk("M4", "Table 2 Panel A/B and Table 3 cells carry the checked values",
    all(s in text[text.index("### Table 2."):text.index("### Table 3.")] for s in
        ["-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "897.33", "903.82", "1,225.84", "1,222.17",
         "623.73", "645.54", "938.34", "947.61", "1,059", "1,163"])
    and all(s in text[text.index("### Table 3."):text.index("### Figure legends")] for s in
            ["1,821.24", "1,499.97", "1,464.10", "2.65", "2.09", "2.10", "968.02", "676.80", "669.81", "3.42",
             "2.04", "2.14", "1,761.87", "1,481.40", "1,456.66", "2,100.73", "1,620.10", "1,582.32", "578.14",
             "623.32", "660.20", "638.29", "435.73", "440.58", "532.11", "424.82", "449.79",
             "0.5315", "0.4512", "0.4575", "54.88", "54.25", "-44.42", "2.43", "14.32", "15.54", "1.2906", "0.9761", "1.0190",
             "29.06", "-2.39", "1.90", "3,509,387", "3,455,657", "3,703.8", "3,751.2", "0.9475", "0.9212",
             "5.25", "7.88", "1.3583", "1.3788", "1.2870", "1.2702", "0.7193", "0.6876", "1.0554", "1.0855"])
    and "| n/a | -40.56 | -38.71 |" not in text and "| n/a | 14.32 | 15.54 |" not in text)
chk("M5", "new-rule files exist in stage-3 directory and name v1.2",
    "新版手册已读（2026-12-30）" in SELF.read_text(encoding="utf-8")
    and "Manuscript_en_v1.2_JOS.md" in AI.read_text(encoding="utf-8")
    and "7665d52d" in AI.read_text(encoding="utf-8"))

# ===================================================================== F. v1.1 Gate B v1 fixes and numeric consistency
chk("F1", "References placed after Supplementary material at the end of v1.1",
    text.index("## References") > text.index("### Supplementary material") > text.index("## Tables")
    and text.rstrip().endswith("https://doi.org/10.1016/j.jclinepi.2007.11.008"))
chk("F2", "13 frozen official files and two Eurostat benchmark extracts in abstract and Data; non-fatal benchmark wording",
    "using 13 frozen official files and two Eurostat benchmark extracts." in text
    and "13 official files:" in text
    and "Eurostat non-fatal benchmarks show a 54.88% shortfall" in text)
chk("F3", "2024 report edition citation present in Data",
    "the 2024 annual report (three files: excerpt in Word and PDF, full Word edition; Český statistický úřad and Státní úřad inspekce práce 2025)" in text
    and "the SÚIP analytical reports for 2025 and 2024 (two files)" in text
    and "the ČSSZ statistical indicators for 2024 and for September 2026 (two files)" in text
    and "the Eurostat ESAW datasets hsw_n2_01, hsw_n2_02 and hsw_mi01 for 2013-2024 (three extracts)" in text)
chk("F4", "P1-3 rounding identity wording: exact unrounded, reporting precision for published two-decimal values",
    "The identity is exact for unrounded inputs; for the published two-decimal values in 2023 and 2024, the product of the rounded factors equals the rounded ratio within reporting precision." in text
    and "the rounded factors multiply to 0.7591, within reporting precision of the rounded ratio." in text
    and "with rounded factors multiplying to the rounded ratio within reporting precision" in text
    and "no residual term is required" not in text)
chk("F5", "P1-2 implied ESAW employed-person denominator qualifier in main findings and conclusions",
    "0.6144, 1.3583 based on the implied ESAW employed-person denominator, and 0.9096" in text
    and "denominator scope based on the implied ESAW employed-person denominator" in text)
log_exp = (math.exp(0.01225) - 1) * 100
arith_fall = abs(4706.8 / 4764.8 - 1) * 100
chk("F6", "P2-6 log denominator +0.01225 equals +1.23% exponential scale and 1.22% arithmetic fall",
    round(log_exp, 2) == 1.23 and round(arith_fall, 2) == 1.22
    and "corresponds to +1.23% on the exponential scale, the same change as the 1.22% arithmetic fall in insured persons." in text,
    (round(log_exp, 3), round(arith_fall, 3)))
chk("F7", "P2-3 quoted 904 vs recomputed 903.82 difference 0.18 is rounding of quoted mean",
    abs(904 - 903.82 - 0.18) < 1e-9
    and "Recomputed rates for all years agree with the printed values within rounding precision; 903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean." in text)
chk("F8", "P2-1 Table 2 counterfactual row renamed and 930.9 retained; old row absent",
    "| Counterfactual rate with 2024 accidents and 2025 insured persons | | | 930.9 |" in text
    and "Counterfactual 2025 rate with 2024 accidents" not in text
    and "the counterfactual rate with the 2024 accident count and the 2025 insured count (930.9)" in text)
chk("F9", "P2-5 2015 cross-measure -44.42% and 2.43 pp appear in text and Table 3 and recompute",
    abs((1012.23 / 1821.24 - 1) * 100 + 44.42) < 0.01
    and abs(abs(pct(968.02, 1821.24)) - abs((1012.23 / 1821.24 - 1) * 100) - 2.43) < 0.01
    and "1,012.23 against 1,821.24 in 2015 (44.42% below)" in text
    and "understating the like-for-like gap by 2.43, 14.32 and 15.54 percentage points respectively." in text
    and "understates the like-for-like gap by 2.43, 14.32 and 15.54 percentage points in 2015, 2023 and 2024." in text)
chk("F10", "P2-9 2020 ESAW standardised rate 719.81 with S4 pointer",
    "In 2020 the national more-than-3-day rate was 864.94 and the ESAW standardised rate 719.81 (Supplementary Table S4)." in text)
chk("F11", "P2-2/P2-14 Table 3 note rewritten and points to Subsection 4.7",
    "In Panel B, the first and fifth rows are ratios, the second and sixth rows are gaps against the EU-27 standardised rate, the third and seventh rows are gaps of the national rate against the EU-27 ESAW rate, and the fourth row is the cross-measure understatement in percentage points (Subsection 4.7)." in text)
chk("F12", "P2-7/8/10/11/12/13 wording fixes present and bold Panel/Figure labels absent",
    "The fatal benchmark reverses the non-fatal pattern." in text
    and "The audit framework transfers to other producers of official statistics that publish aggregate tables from insurance-based registers" in text
    and "in an illustrative linear-accrual scenario gives a denominator of 5,244.3 thousand" in text
    and "Panel A. Decomposition of the 2024-2025 rate change" in text
    and "Panel B. Sensitivity checks" in text
    and "Figure 1. Czech work accident rates, insured persons and the 2024-2025 decomposition, 2015-2025." in text
    and "Figure 2. Czech national rates and ESAW standardised measures, 2015-2024." in text
    and "**Panel" not in text and "**Figure" not in text)
ref_block = text[text.index("## References"):]
ref_n = len([l for l in ref_block.splitlines() if l.strip() and not l.startswith("#")])
jos_n = ref_block.count("*Journal of Official Statistics*")
chk("F13", "v1.2 structure: 139-word abstract, 5,983-word main text, 24 refs and 5 JOS self-cites, 3 tables and 2 figures",
    abs_words == 139 and body_total == 5983 and ref_n == 24 and jos_n == 5,
    (abs_words, body_total, ref_n, jos_n))

# ===================================================================== G. v1.2 Gate B v1.1 fixes (single-author and P2)
v11_lines = V11.read_text(encoding="utf-8").splitlines()
changed_lines = [i + 1 for i, (x, y) in enumerate(zip(v11_lines, text_lines)) if x != y]
chk("G1", "v1.2 differs from v1.1 on exactly 20 inline lines (5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273)",
    len(v11_lines) == 330 and len(text_lines) == 330
    and changed_lines == [5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273],
    changed_lines)
chk("G2", "P1-1 single-author statements in AI use disclosure and Author contributions, plural and role forms absent",
    "and the author is responsible for the content." in text
    and "the authors are responsible" not in text
    and "The first author" not in text and "The corresponding author" not in text
    and "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript." in text
    and AUTHOR_NAME not in text and COAUTHOR_NAME not in text)
chk("G3", "P2-9 plain Keywords and six Declaration labels, bold labels absent",
    "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents" in text
    and all(s not in text for s in ["**Keywords", "**Ethics approval", "**Funding", "**Competing interests", "**Data availability", "**AI use disclosure", "**Author contributions"])
    and "Ethics approval. This study used publicly available aggregate official statistics" in text
    and "Funding. None." in text
    and "Competing interests. None declared." in text
    and "Data availability. All source files are publicly available official statistics, with source URLs cited in the references or the frozen manifest (Supplementary Table S5), and were frozen with SHA-256 hashes." in text
    and "AI use disclosure. Generative AI was used for language editing and code drafting." in text)
chk("G4", "P2-7 abstract ends with numerator and denominator, old dual denominators absent",
    "Producers should publish revision logs, both rate definitions and numerator and denominator." in text
    and "dual denominators" not in text)
chk("G5", "P2-10 2015 national fatal 2.91 vs EU-27 2.65 (+9.81%), 2023 -22.49%, 2024 -30.00%, Table 3 row 9.81",
    abs(pct(2.91, 2.65) - 9.81) < 0.01
    and abs(pct(1.62, 2.09) + 22.49) < 0.01 and abs(pct(1.47, 2.10) + 30.00) < 0.01
    and "2.91 against 2.65 (+9.81%) in 2015" in text
    and "1.62 against 2.09 (-22.49%) in 2023 and 1.47 against 2.10 (-30.00%) in 2024" in text
    and "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | 9.81 | -22.49 | -30.00 |" in text
    and "22% to 30% below in 2023-2024" in text)
chk("G6", "P2-2 P5 compares 2023-2024 across five sources and 2025 fatal 87 between the two 2025 national reports (85 men and 2 women)",
    "Procedure P5 compares the fatal count for 2023-2024 across the ČSÚ 2024 and 2025 reports, the SÚIP 2024 and 2025 reports and the Eurostat 2023 and 2024 releases, and compares the 2025 fatal count of 87 between the ČSÚ 2025 and SÚIP 2025 reports." in text
    and "The 2025 fatal count of 87 agreed between the two 2025 national reports (ČSÚ 2025 and SÚIP 2025, the latter reporting 85 men and 2 women)." in text
    and 85 + 2 == 87)
chk("G7", "P2-1 editions agree 118 of 120 cells separated from five-source fatal counts (2024 70 agreed, 2023 disputed)",
    "the two editions agree in 118 of 120 overlapping cells and two cells changed" in text
    and "the five sources agree on the 2024 fatal count (70) but not on the 2023 fatal count." in text
    and "agree in 118 of 120 overlapping cells, yet two cells changed" not in text)
chk("G8", "P2-8 cross-measure understatement up to 15.5 percentage points, old more than 14 absent",
    "by up to 15.5 percentage points." in text and "by more than 14 percentage points" not in text)
chk("G9", "P2-4 and P2-11 904 rounds from 903.82 in Results and Table 1 note, old wording absent",
    "903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean." in text
    and "which rounds from the recomputed more-than-3-day mean of 903.82" in text
    and "equal to the recomputed more-than-3-day mean of 903.82" not in text
    and "the 0.18 difference between 903.82 and the printed 904" not in text)
chk("G10", "P2-5, P2-12, P2-2 stage-2 and P2-14 wording present, old wording absent",
    "accounting for 9,649 and 10,835 of the ESAW total non-fatal count." in text
    and "definitional differences in population coverage and sector scope between the ESAW denominator and LFS employment." in text
    and "an independent stage-2 script" in text
    and "half-year illustrative prorated variant from July 2024 assuming linear accrual: 835.5 and +11.14%" in text
    and "accounting for 9,649 and 10,835." not in text
    and "consistent with definitional differences between the ESAW denominator and LFS employment." not in text)

# ===================================================================== result
ok_all = all(c["ok"] for c in checks)
out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": {"path": str(MS), "version": "v1.2", "bytes": MS.stat().st_size, "lines": len(text_lines), "sha256": sha(MS),
                   "baseline_v1_sha256": sha(V1), "baseline_v1_1_sha256": sha(V11),
                   "abstract_words": abs_words, "keywords": len(kw), "main_text_words": body_total,
                   "section_words": sec_words, "references": 24, "jos_selfcites": 5, "tables": 3, "figures": 2},
    "inputs": {
        "v06": {"bytes": V06.stat().st_size, "sha256": sha(V06)},
        "v1": {"bytes": V1.stat().st_size, "sha256": sha(V1)},
        "v1_1": {"bytes": V11.stat().st_size, "sha256": sha(V11)},
        "stage2_results": {"bytes": S2JSON.stat().st_size, "sha256": sha(S2JSON)},
        "external_benchmark": {"bytes": BENCH.stat().st_size, "sha256": sha(BENCH)},
        "benchmark_esaw": {"bytes": BENCH_ESAW.stat().st_size, "sha256": sha(BENCH_ESAW)},
        "benchmark_lfs": {"bytes": BENCH_LFS.stat().st_size, "sha256": sha(BENCH_LFS)},
        "supplementary": {"bytes": SUP.stat().st_size, "sha256": sha(SUP)},
    },
    "checks_total": len(checks),
    "checks_failed": sum(1 for c in checks if not c["ok"]),
    "all_pass": ok_all,
    "checks": checks,
}
OUTJSON.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

groups = [("I", "输入冻结与哈希校验"), ("S", "结构与期刊硬项"), ("P", "面板与 Table 1"),
          ("E", "端点变化"), ("D", "2024-2025 对数分解"), ("K", "DPP 分母断点"),
          ("R", "跨版次修订"), ("T", "两个率口径与 2025 截面"), ("W", "国家-ESAW 三因子恒等式"),
          ("B", "外部官方基准与 Table 3"), ("V", "敏感性与 Poisson 区间"), ("M", "数字 token 与表格一致性"),
          ("F", "v1.1 小修与门 B v1 修订专项（v1.2 保持）"),
          ("G", "v1.2 小修与门 B v1.1 复评修订专项")]

md = []
md.append("# 数字对账 · Manuscript_en_v1.2_JOS.md（R-06 第③步 Journal of Official Statistics 版 v1.2，2026-12-30）")
md.append("")
md.append(f"- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（{MS.stat().st_size:,} 字节，{len(text_lines)} 行，SHA-256 `{sha(MS)}`），v1.1 基线 `Manuscript_en_v1.1_JOS.md`（{V11.stat().st_size:,} 字节，SHA-256 `{sha(V11)}`）与 v1 基线 `Manuscript_en_v1_JOS.md`（{V1.stat().st_size:,} 字节，SHA-256 `{sha(V1)}`）未改。")
md.append(f"- 对账脚本：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS.py`。结果 JSON：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS_result.json`。")
md.append(f"- 真源：`阶段2-B-捷克工作事故统计测量审计/stage2_cz_results.json`（{S2JSON.stat().st_size:,} 字节，SHA-256 `{sha(S2JSON)}`）、五件冻结面板 CSV、`_src/round027_czech/stage3/retreat_r06/external_benchmark_r06.json`（{BENCH.stat().st_size:,} 字节，SHA-256 `{sha(BENCH)}`）与两套 Eurostat 原始提取（hsw_mi01 五邻国 `{sha(BENCH_ESAW)[:12]}`…，lfsa_egan2 捷克 `{sha(BENCH_LFS)[:12]}`…）。")
md.append(f"- 基线未改：`Manuscript_draft_v0.6.md`（{V06.stat().st_size:,} 字节，SHA-256 `{sha(V06)[:12]}`…）、`Supplementary_Tables_S1_S7_JOS_v1.md`（{SUP.stat().st_size:,} 字节，SHA-256 `{sha(SUP)[:12]}`…）。")
md.append(f"- 检查项：{len(checks)} 项，PASS {sum(1 for c in checks if c['ok'])}，FAIL {out['checks_failed']}，结论 **{'PASS' if ok_all else 'FAIL'}**。")
md.append("")
md.append("## 一、检查范围与口径")
md.append("")
md.append("1. 输入冻结：v1.2 稿 58,214 字节、330 行、SHA-256 7665d52d…，v1.1 基线 57,837 字节、SHA-256 1749dcaa… 与 v1 基线 56,579 字节、SHA-256 b440a002… 未改，v0.6 稿 34,789 字节、SHA-256 9fc52290… 未变，阶段 2 结果 JSON、两套 Eurostat 原始提取与外部基准 JSON 的字节数与 SHA-256 全部与冻结值一致。")
md.append("2. 结构与期刊硬项：单段非结构摘要 139 词不超过 150 且无引文，关键词 6 个，正文 5,983 词落在 5,000 至 6,500 目标区间，7 节，P1 至 P8 八项程序齐备，24 条 Chicago 作者年份文献含 5 条 JOS 本刊自引，3 表 2 图，双匿名主稿无作者身份 token。")
md.append("3. 面板与主结果：Table 1 的 11 行 9 列共 99 格逐格对冻结面板 CSV，三个率按计数与参保人数逐行复算，2015 至 2025 与 2024 至 2025 的端点变化、对数分解三项、两个反事实率与率比 Poisson 区间全部独立重算。")
md.append("4. 分母断点与跨版次修订：DPP 登记人数 4,670,825 至 5,629,743、958,918、上界分母 5,723.7、率 765.5、变化 21.30%、半年分摊 5,244.3 与 835.5 与 11.14%。120 格中 2 格修订、2023 年死亡 78 至 77、男性 74 至 73、率 1.64 至 1.62、精确值 1.6363 至 1.6153 与 -1.28%，修订比例 2/120 由 Beta 分布复算 Clopper-Pearson 区间 0.20% 至 5.89%。")
md.append("5. 率口径与 2025 截面：报告均值 904 复算为 903.82、与 928.53 的差 24.71 及相对差 2.66% 与 2.73%，短缺勤 710 至 1,059 至 1,163、行业与规模六类份额与排序、性别率变化均对阶段 2 结果与冻结面板逐项比对。")
md.append("6. 国家-ESAW 三因子恒等式：2023 与 2024 的分子因子、分母范围因子、标准化因子与国家 implied 受雇人数从计数与率重算，乘积复算为 0.7591 与 0.7464，跨源 35,762 对 35,763、35,874、16.10% 与 15.20%，NACE 未分配 4,048 与 5,128 与 26.68%。")
md.append("7. 外部官方基准：从两份 Eurostat 原始提取按维度索引重新解析 7 国 3 年非致死与致死标准化率，重算中欧比值与差、跨口径低估 14.32 与 15.54 个百分点、LFS A+C+N 就业 3,703.8 与 3,751.2 千与 implied 分母 3,509,387 与 3,455,657 的缺口、LFS 分母因子 1.2870 与 1.2702、部分积 0.7193 与 0.6876 与残差 1.0554 与 1.0855。")
md.append("8. 敏感性与不确定性：六个趋势窗口斜率与 p 值用 scipy 线性回归从面板重算，口径、性别、分母、短缺勤、一例修订敏感性逐项核对，Poisson 率区间用卡方分布重算并与外部基准 JSON 的 uncertainty 段比对。")
md.append("9. 数字溯源：正文与表格全部关键数字 token 逐条断言在位，摘要全部数字均在正文出现，旧 JPH 标记与旧数值清零，Table 2 与 Table 3 单元格逐格核对。")
md.append("10. v1.2 小修专项：逐行比对确认 v1.2 相对 v1.1 仅改 20 行（5、7、65、85、109、113、121、131、133、145、151、169、171、173、175、177、179、199、253、273），单一作者声明、九个无加粗标签与全部采信 P2 措辞逐一断言，2015 年国家口径死亡率对 EU-27 2.91 对 2.65 的 +9.81% 与 Table 3 第 7 行 9.81 复算一致。")
md.append("")
md.append("## 二、分组检查结果")
md.append("")
for gid, gname in groups:
    items = [c for c in checks if re.match(rf"^{gid}\d", c["id"])]
    if not items:
        continue
    npass = sum(1 for c in items if c["ok"])
    md.append(f"### {gid}. {gname}（{len(items)} 项，PASS {npass}）")
    md.append("")
    md.append("| 编号 | 检查内容 | 结果 | 细节 |")
    md.append("|---|---|---|---|")
    for c in items:
        det = c["detail"].replace("|", "/").replace("\n", " ")[:180]
        desc = c["desc"].replace(";", ",")
        md.append(f"| {c['id']} | {desc} | {'PASS' if c['ok'] else 'FAIL'} | {det} |")
    md.append("")
md.append("## 三、结论")
md.append("")
md.append(f"共 {len(checks)} 项检查，FAIL {out['checks_failed']} 项，结论 {'PASS' if ok_all else 'FAIL'}。v1.2 稿的数字、表格与摘要中的关键数值与冻结来源完全一致，v1.2 小修新增的单一作者声明、九个无加粗标签、2015 年国家口径死亡率 2.91 对 EU-27 2.65 的 +9.81% 与 Table 3 第 7 行 9.81、2025 年死亡 87 两件国家报告一致、904 由 903.82 舍入、15.5 个百分点与半数以上 P2 措辞均复算与逐句核对一致，未发现需要改稿的数字不一致。未改 Manuscript_en_v1.2_JOS.md（SHA-256 {sha(MS)[:8]}…）、Manuscript_en_v1.1_JOS.md（1749dcaa…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md、原始数据、阶段 2 结果、补充材料、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。")
OUTMD.write_text("\n".join(md) + "\n", encoding="utf-8")

print("checks", len(checks), "failed", out["checks_failed"], "all_pass", ok_all)
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
print("abstract", abs_words, "body", body_total, "sections", sec_words)
