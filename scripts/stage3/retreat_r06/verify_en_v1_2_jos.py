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

"""Verification for the JOS v1.2 manuscript and companion records (R-06 Gate B v1.1 P1-1 and P2 fixes)."""
import csv
import hashlib
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
STAGE2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
R06 = BASE / "_src" / "round027_czech" / "stage3" / "retreat_r06"

MS = S3 / "Manuscript_en_v1.2_JOS.md"
V1 = S3 / "Manuscript_en_v1_JOS.md"
TP = S3 / "Title_Page_JOS_v1.md"
SUP = S3 / "Supplementary_Tables_S1_S7_JOS_v1.md"
INN = S3 / "创新性评估_JOS_v1_20261230.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
BENCH = R06 / "external_benchmark_r06.json"
S2JSON = STAGE2 / "stage2_cz_results.json"
PANEL = STAGE2 / "cz_main_panel_2015_2025.csv"

checks = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        raise AssertionError(f"{name}: {detail}")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def wc_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*", s))


def plain(s: str) -> str:
    return "\n".join(l for l in s.splitlines() if not l.startswith("#"))


def main():
    t = MS.read_text(encoding="utf-8")
    lines = t.splitlines()
    meta = {
        "manuscript": {"bytes": MS.stat().st_size, "sha256": sha(MS), "lines": len(lines)},
    }

    # frozen baselines unchanged
    check("v1 unchanged",
          sha(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6",
          sha(V1))
    check("v0.6 unchanged",
          sha(V06) == "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254",
          sha(V06))
    check("v1.1 unchanged",
          sha(S3 / "Manuscript_en_v1.1_JOS.md") == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51",
          sha(S3 / "Manuscript_en_v1.1_JOS.md"))
    check("v1.2 sha256",
          sha(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d",
          sha(MS))

    # ---- structure ----
    check("title JOS", lines[0].startswith("# Auditing the quality of official work accident statistics") and "Czechia, 2015-2025" in lines[0], lines[0])
    m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", t, re.S)
    check("abstract block", m is not None)
    abstract = m.group(1).strip()
    kw = m.group(2).strip().split("; ")
    check("abstract single paragraph", "\n\n" not in abstract)
    check("abstract word count <=150", len(abstract.split()) <= 150, len(abstract.split()))
    check("abstract word count >=120", len(abstract.split()) >= 120, len(abstract.split()))
    check("abstract word count == 139", len(abstract.split()) == 139, len(abstract.split()))
    check("abstract no citations", ("et al." not in abstract) and ("(" not in abstract) and ("doi" not in abstract) and ("2026a" not in abstract))
    check("keywords 6", len(kw) == 6, kw)
    check("title has no author identity", AUTHOR_NAME not in lines[0] and COAUTHOR_NAME not in lines[0])

    body_start = t.index("## 1. Introduction")
    tables_pos = t.index("## Tables")
    refs_pos = t.index("## References")
    supp_pos = t.index("### Supplementary material")
    check("References last after Supplementary material", refs_pos > supp_pos > tables_pos > body_start, (tables_pos, supp_pos, refs_pos))
    body = t[body_start:tables_pos]
    prosaic = t[body_start:refs_pos]

    def sec_text(start_heading, end_heading):
        a = t.index(start_heading)
        b = t.index(end_heading) if end_heading else len(t)
        return plain(t[a:b])

    secs = {
        "introduction": sec_text("## 1. Introduction", "## 2."),
        "data": sec_text("## 2. Data", "## 3."),
        "methods": sec_text("## 3. Audit", "## 4."),
        "results": sec_text("## 4. Results", "## 5."),
        "discussion": sec_text("## 5. Discussion", "## 6."),
        "conclusions": sec_text("## 6. Conclusions", "## 7."),
    }
    sec_wc = {k: wc_words(v) for k, v in secs.items()}
    main_total = sum(sec_wc.values())
    meta["word_counts"] = {"abstract_words": len(abstract.split()), "sections": sec_wc, "main_text": main_total}
    check("main text 5000-6500", 5000 <= main_total <= 6500, main_total)
    check("main text == 5983", main_total == 5983, main_total)
    check("section word counts v1.2",
          sec_wc == {"introduction": 790, "data": 435, "methods": 1165, "results": 2259, "discussion": 1140, "conclusions": 194},
          sec_wc)
    check("each section > 150 words", all(v > 150 for v in sec_wc.values()), sec_wc)

    # ---- anonymity ----
    forbidden = [AUTHOR_NAME, COAUTHOR_NAME, AUTHOR_ID, EMAIL_DOMAIN, "ORCID",
                 REPO_OWNER, "China University of Mining", "Xuzhou",
                 "Journal of Public Health", "JPH", "Learning Outcomes", "Clinical Relevance"]
    for tok in forbidden:
        check(f"anonymous/clean: no '{tok}'", tok not in t, "")
    check("no Chinese characters", len(re.findall(r"[\u4e00-\u9fff]", t)) == 0, len(re.findall(r"[\u4e00-\u9fff]", t)))
    check("no numeric bracket citations", re.search(r"\[\d+(?:,\s*\d+)*\]", prosaic) is None)

    # ---- submissions style ----
    check("Subsection references >= 5", t.count("Subsection ") >= 5, t.count("Subsection "))
    check("no Section X.Y references", re.search(r"Section\s+\d+\.\d+", t) is None)
    check("em dash absent", "\u2014" not in t)
    check("no footnote markers", re.search(r"\[\^", t) is None)

    # ---- references ----
    refs_block = t[refs_pos:]
    ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
    check("references = 24", len(ref_lines) == 24, len(ref_lines))
    jos_refs = [l for l in ref_lines if "*Journal of Official Statistics*" in l]
    check("JOS self-cites = 5", len(jos_refs) == 5, len(jos_refs))
    for name in ["Balk, B. M. 2025", "Ballerini, V.", "Gootzen, Y. A. P. M.", "Scholtus, S. 2025", "Smith, P. A."]:
        check(f"JOS ref present: {name}", any(l.startswith(name) for l in ref_lines), "")
        check(f"JOS ref cited in body: {name}", name.split(",")[0].split()[0] in body, name)
    check("JOS citations in body", all(x in body for x in ["Ballerini et al. 2025", "Smith, van den Brakel, and Horsfield 2024", "Balk 2025", "Scholtus 2025", "Gootzen, van Delden, and Daas 2026"]))
    check("no JPH references", "Journal of Public Health" not in refs_block)
    check("DOI count >= 10", refs_block.count("https://doi.org/") >= 10, refs_block.count("https://doi.org/"))
    first_tokens = ["Balk", "Ballerini", "Česká správa sociálního zabezpečení", "Český statistický úřad", "Eurostat",
                    "Gootzen", "Hollá", "Koštuříková", "Krügerová", "Ministerstvo práce", "Nedělka",
                    "Scholtus", "Smith", "Státní úřad inspekce práce", "von Elm"]
    for tok in first_tokens:
        check(f"cited in body: {tok}", tok in body, tok)
    for y in ["2026a", "2026b", "2026c", "2026d", "2026e", "2026f"]:
        check(f"Eurostat {y} cited", y in body, y)

    # ---- Table 1 vs frozen panel CSV ----
    t1 = t[t.index("### Table 1."):t.index("### Table 2.")]
    rows = []
    for l in t1.splitlines():
        if l.startswith("| ") and "---" not in l and not l.startswith("| Year"):
            cells = [c.strip() for c in l.strip("|").split("|")]
            rows.append(cells)
    check("Table 1 has 11 data rows", len(rows) == 11, len(rows))
    panel = {r["year"]: r for r in csv.DictReader(PANEL.open(encoding="utf-8-sig"))}
    for r in rows:
        yr, allc, gt3, sev, fat, ins, ar, gr, fr = r
        p = panel[yr]
        check(f"T1 {yr} counts",
              int(allc.replace(",", "")) == int(p["accidents_all"]) and int(gt3.replace(",", "")) == int(p["gt3_all"])
              and int(sev.replace(",", "")) == int(p["severe_all"]) and int(fat.replace(",", "")) == int(p["fatal_all"])
              and abs(float(ins.replace(",", "")) - float(p["insured_total_k"])) < 1e-9, r)
        for got, key, tol in [(ar, "rate_all_per100k", 0.01), (gr, "rate_gt3_per100k", 0.01), (fr, "rate_fatal_per100k", 0.01)]:
            check(f"T1 {yr} {key}", abs(float(got.replace(",", "")) - float(p[key])) <= tol, (got, p[key]))
        check(f"T1 {yr} rate recompute",
              abs(int(allc.replace(",", "")) / (float(ins.replace(",", "")) * 1000) * 100000 - float(ar.replace(",", ""))) < 0.01)

    # ---- key numbers in text ----
    s2 = json.loads(S2JSON.read_text(encoding="utf-8"))
    bench = json.loads(BENCH.read_text(encoding="utf-8"))
    check("benchmark 26 checks 0 failed", bench["n_checks"] == 26 and bench["n_failed"] == 0, (bench["n_checks"], bench["n_failed"]))
    must = [
        "46,331", "43,704", "4,507.0", "4,706.8", "1,027.98", "928.53", "-5.67%", "+4.43%", "-9.67%",
        "43,815", "4,764.8", "-0.25%", "-1.22%", "+0.98%", "919.56", "917.2", "930.9", "-0.00254", "+0.01225", "+0.00971",
        "0.9975", "0.9878", "1.0098", "0.9965-1.0232",
        "958,918", "5,723.7", "20.13%", "765.5", "21.30%", "5,244.3", "10.06%", "835.5", "11.14%",
        "4,670,825", "5,629,743", "4,667.9", "4,669.4", "5,025,381", "4,438,074", "587,307", "11.69%",
        "120 comparable cells", "78 to 77", "74 to 73", "1.6363", "1.6153", "-1.28%", "1.67%", "0.20% to 5.89%", "26.09%", "+24.29%",
        "904", "903.82", "24.71", "2.66%", "2.73%", "710", "1,163", "1.53%", "63.80%", "9.82%",
        "42,541", "15,086", "14,558", "34.22%", "5,161", "12.13%", "4,178", "3,380", "3,065", "56.2%",
        "2,378", "2,171", "1,745", "1,450", "1,304", "33.5-fold", "12,761", "30.00%", "11,167", "26.25%",
        "7,733", "18.18%", "6,094", "14.33%", "4,526", "10.64%", "260", "0.61%", "41.91%", "11.15%",
        "1,225.84", "1,222.17", "-0.30%", "623.73", "645.54", "+3.50%",
        "676.8", "891.56", "912.04", "24.09%", "0.7591", "0.6144", "26,113", "42,500", "1.3583",
        "4,766,900", "3,509,387", "0.9096", "744.09", "0.8415", "35,762", "0.7302",
        "669.81", "897.33", "-25.36%", "0.7464", "0.5856", "1.3788", "0.9244",
        "35,763", "35,874", "16.10%", "42,756", "15.20%", "36,076", "31,714", "30,746", "4,048", "5,128", "26.68%",
        "968.02", "1,012.23", "11.35%", "-4.37%", "2.04", "2.14", "25.93%", "45.58%",
        "1,499.97", "1,464.10", "1,821.24", "54.88%", "0.4512", "54.25%", "0.4575", "46.85%",
        "30.81%", "19.61%", "660.20", "449.79", "440.58", "1,582.32", "1,456.66",
        "40.56%", "38.71%", "14.32", "15.54", "2.09", "-2.39%", "1.90%", "3.42", "2.65", "29.06%",
        "37.43%", "20.75%", "22.49%", "30.00%", "44.42", "2.43", "719.81",
        "3,703.8", "3,751.2", "5,042.0", "5,171.0", "3,455,657", "5.25%", "7.88%",
        "1.2870", "1.2702", "0.7193", "0.6876", "-28.07%", "-31.24%", "1.0554", "1.0855", "5.54%", "8.55%",
        "1.15-1.86", "1.48-2.28", "0.92-1.72", "0.91-1.70", "919.8-937.3", "911.0-928.2", "1.27-2.02",
        "12.18", "23.31", "2.55", "98.47%", "97.34%", "2.01%", "0.61%",
    ]
    for s in must:
        check(f"text contains {s}", s in t, "")
    # old values / superseded wording absent
    for bad in ["Reviewed for JPH", "JPH", "25.85%", "1.24 (95% CI 0.91 to 1.70)",
                "ten further official files", "no residual term is required",
                "Counterfactual 2025 rate with 2024 accidents", "reverses in the other direction",
                "factorises exactly as numerator factor", "**Panel", "**Figure",
                "other insurance-based official statistics that publish aggregate tables"]:
        check(f"old value absent: {bad}", bad not in t, bad)

    # ---- Gate B v1 P1/P2 fixes present ----
    fixes = [
        ("P1-1 abstract 13 files", "using 13 frozen official files and two Eurostat benchmark extracts."),
        ("P1-1 L027 enumeration head", "13 official files:"),
        ("P1-1 L027 2024 report three files", "the 2024 annual report (three files: excerpt in Word and PDF, full Word edition; Český statistický úřad and Státní úřad inspekce práce 2025)"),
        ("P1-1 L027 SÚIP two files", "the SÚIP analytical reports for 2025 and 2024 (two files)"),
        ("P1-1 L027 ČSSZ two files", "the ČSSZ statistical indicators for 2024 and for September 2026 (two files)"),
        ("P1-1 L027 Eurostat three extracts", "the Eurostat ESAW datasets hsw_n2_01, hsw_n2_02 and hsw_mi01 for 2013-2024 (three extracts)"),
        ("P1-2 L145 implied denominator", "0.6144, 1.3583 based on the implied ESAW employed-person denominator, and 0.9096"),
        ("P1-2 L165 implied denominator", "denominator scope based on the implied ESAW employed-person denominator"),
        ("P1-3 L073 unrounded exact", "The identity is exact for unrounded inputs; for the published two-decimal values in 2023 and 2024, the product of the rounded factors equals the rounded ratio within reporting precision."),
        ("P1-3 L119 rounded reporting precision", "the rounded factors multiply to 0.7591, within reporting precision of the rounded ratio."),
        ("P1-3 L165 rounded reporting precision", "with rounded factors multiplying to the rounded ratio within reporting precision"),
        ("P2-1 Table 2 row rename", "| Counterfactual rate with 2024 accidents and 2025 insured persons | | | 930.9 |"),
        ("P2-2 Table 3 note", "In Panel B, the first and fifth rows are ratios, the second and sixth rows are gaps against the EU-27 standardised rate, the third and seventh rows are gaps of the national rate against the EU-27 ESAW rate, and the fourth row is the cross-measure understatement in percentage points (Subsection 4.7)."),
        ("P2-11 rounded-to-904 wording", "Recomputed rates for all years agree with the printed values within rounding precision; 903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean."),
        ("P2-4 2024 report citation", "Český statistický úřad and Státní úřad inspekce práce 2025"),
        ("P2-5 2015 cross-measure text", "1,012.23 against 1,821.24 in 2015 (44.42% below)"),
        ("P2-5 2015 understatement text", "understating the like-for-like gap by 2.43, 14.32 and 15.54 percentage points respectively."),
        ("P2-5 Table 3 row 3", "| Czech national more-than-3-day rate vs EU-27 ESAW rate (%) | -44.42 | -40.56 | -38.71 |"),
        ("P2-5 Table 3 row 4", "| Cross-measure understatement of the gap (percentage points) | 2.43 | 14.32 | 15.54 |"),
        ("P2-6 log effect equivalence", "The log denominator contribution of +0.01225 corresponds to +1.23% on the exponential scale, the same change as the 1.22% arithmetic fall in insured persons."),
        ("P2-7 references last", "## References"),
        ("P2-8 producers wording", "The audit framework transfers to other producers of official statistics that publish aggregate tables from insurance-based registers across overlapping editions and an international indicator."),
        ("P2-9 2020 ESAW pointer", "In 2020 the national more-than-3-day rate was 864.94 and the ESAW standardised rate 719.81 (Supplementary Table S4)."),
        ("P2-10 Panel A plain", "Panel A. Decomposition of the 2024-2025 rate change"),
        ("P2-10 Panel B plain", "Panel B. Sensitivity checks"),
        ("P2-10 Figure 1 plain", "Figure 1. Czech work accident rates, insured persons and the 2024-2025 decomposition, 2015-2025."),
        ("P2-10 Figure 2 plain", "Figure 2. Czech national rates and ESAW standardised measures, 2015-2024."),
        ("P2-11 illustrative linear accrual", "in an illustrative linear-accrual scenario gives a denominator of 5,244.3 thousand"),
        ("P2-12 abstract non-fatal", "Eurostat non-fatal benchmarks show a 54.88% shortfall"),
        ("P2-13 fatal benchmark wording", "The fatal benchmark reverses the non-fatal pattern."),
        ("P2-14 subsection pointer", "(Subsection 4.7)"),
    ]
    for name, s in fixes:
        check(name, s in t, "")

    # ---- Gate B v1.1 P1-1 and P2 fixes present in v1.2 ----
    v12_fixes = [
        ("P1-1 single-author AI disclosure", "AI use disclosure. Generative AI was used for language editing and code drafting. All outputs were verified against the frozen source files, and the author is responsible for the content."),
        ("P1-1 single-author contributions", "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript."),
        ("P2-1 L145 edition/source split", "the two editions agree in 118 of 120 overlapping cells and two cells changed, both 2023 fatal accidents (total 78 to 77, men 74 to 73); the five sources agree on the 2024 fatal count (70) but not on the 2023 fatal count."),
        ("P2-2 L065 P5 scope and 2025 count", "and compares the 2025 fatal count of 87 between the ČSÚ 2025 and SÚIP 2025 reports."),
        ("P2-2 L109 2025 agreement", "The 2025 fatal count of 87 agreed between the two 2025 national reports (ČSÚ 2025 and SÚIP 2025, the latter reporting 85 men and 2 women)."),
        ("P2-4 Table 1 note rounds", "The report summary cites an industry mean rate of 904 (figure 4.16), which rounds from the recomputed more-than-3-day mean of 903.82 and is 24.71 per 100,000 (2.66%) below"),
        ("P2-5 L121 base", "with non-A+C-N sections accounting for 9,649 and 10,835 of the ESAW total non-fatal count."),
        ("P2-6 L175 URL wording", "with source URLs cited in the references or the frozen manifest (Supplementary Table S5), and were frozen with SHA-256 hashes."),
        ("P2-7 abstract numerator and denominator", "Producers should publish revision logs, both rate definitions and numerator and denominator."),
        ("P2-8 L151 up to 15.5", "understates the gap against the EU-27 by up to 15.5 percentage points."),
        ("P2-9 Keywords plain", "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents"),
        ("P2-9 Declarations plain", "Ethics approval. This study used publicly available aggregate official statistics"),
        ("P2-10 L131 2015 national fatal +9.81", "By contrast, the Czech national fatal rate compared with the EU-27 ESAW fatal rate gives 2.91 against 2.65 (+9.81%) in 2015, 1.62 against 2.09 (-22.49%) in 2023 and 1.47 against 2.10 (-30.00%) in 2024."),
        ("P2-10 Table 3 row 7 value", "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | 9.81 | -22.49 | -30.00 |"),
        ("P2-12 L133 residual wording", "consistent with definitional differences in population coverage and sector scope between the ESAW denominator and LFS employment."),
        ("P2-14 Figure 1D illustrative", "(half-year illustrative prorated variant from July 2024 assuming linear accrual: 835.5 and +11.14%)"),
        ("P1-2 optional stage-2 script", "and an independent stage-2 script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure)."),
    ]
    for name, s in v12_fixes:
        check(name, s in t, "")

    for bad in ["dual denominators", "two editions and five sources agree",
                "equal to the recomputed more-than-3-day mean of 903.82",
                "with non-A+C-N sections accounting for 9,649 and 10,835.",
                "by more than 14 percentage points", "the authors are responsible",
                "The first author", "The corresponding author",
                "half-year prorated from July 2024", "| n/a | -22.49 | -30.00 |",
                "**Keywords", "**Ethics approval", "**Funding", "**Competing interests",
                "**Data availability", "**AI use disclosure", "**Author contributions"]:
        check(f"v1.2 old wording/label absent: {bad}", bad not in t, bad)
    check("v1.2 no bold markup remains", "**" not in t, t.count("**"))

    # ---- Table 2/3 presence ----
    t2 = t[t.index("### Table 2."):t.index("### Table 3.")]
    for s in ["-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "897.33", "903.82", "1,225.84", "938.34", "1,163",
              "Counterfactual rate with 2024 accidents and 2025 insured persons"]:
        check(f"Table 2 has {s}", s in t2, "")
    t3 = t[t.index("### Table 3."):t.index("### Figure legends")]
    for s in ["1,821.24", "1,499.97", "1,464.10", "2.65", "2.09", "2.10", "968.02", "676.80", "669.81", "3.42", "2.04", "2.14",
              "0.5315", "0.4512", "0.4575", "54.88", "54.25", "14.32", "15.54", "0.9761", "1.0190", "-2.39", "1.90",
              "3,509,387", "3,455,657", "3,703.8", "3,751.2", "1.2870", "1.2702", "0.7193", "0.6876", "1.0554", "1.0855",
              "-44.42", "2.43"]:
        check(f"Table 3 has {s}", s in t3, "")
    check("Table 3 Panel B 2015 cross-measure no n/a",
          ("| n/a | -40.56 | -38.71 |" not in t3) and ("| n/a | 14.32 | 15.54 |" not in t3), "")

    # cross-check benchmark values independently from JSON
    b = bench["benchmark"]
    check("bench cz 2023 gap == -54.88", f"{b['cz_vs_eu27_nonfatal']['2023_gap_pct']:.2f}" == "-54.88")
    check("bench cz 2024 gap == -54.25", f"{b['cz_vs_eu27_nonfatal']['2024_gap_pct']:.2f}" == "-54.25")
    check("bench naive 2023 == -40.56", f"{b['naive_cross_measure']['2023_native_gap_pct']:.2f}" == "-40.56")
    check("bench naive understate 2024 == 15.54", f"{b['naive_cross_measure']['2024_understatement_pp']:.2f}" == "15.54")
    check("bench fatal 2023 == -2.39", f"{b['fatal_cz_vs_eu27']['2023_gap_pct']:.2f}" == "-2.39")
    check("bench fatal 2024 == 1.90", f"{b['fatal_cz_vs_eu27']['2024_gap_pct']:.2f}" == "1.90")
    check("bench LFS 2023 den factor 1.2870", f"{b['lfs_denominator_check']['2023']['den_factor_lfs']:.4f}" == "1.2870")
    check("bench LFS 2024 residual 1.0855", f"{b['lfs_denominator_check']['2024']['residual_ratio']:.4f}" == "1.0855")
    check("unc fatal rate ratio 1.2582", f"{b['uncertainty']['fatal_rate_ratio_2024_2025']['ratio']:.4f}" == "1.2582")

    # independent arithmetic recomputation from frozen stage2 values
    check("recompute log net", abs((-0.00254 + 0.01225) - 0.00971) < 1e-9)
    check("recompute ESAW product 2023", abs(0.6144 * 1.3583 * 0.9096 - 0.7591) < 5e-5, 0.6144 * 1.3583 * 0.9096)
    check("recompute ESAW product 2024", abs(0.5856 * 1.3788 * 0.9244 - 0.7464) < 5e-5, 0.5856 * 1.3788 * 0.9244)
    check("recompute DPP denominator", abs(4764.8 + 958.918 - 5723.718) < 0.01)
    check("recompute DPP rate", abs(100000 * 43815 / 5723718 - 765.5) < 0.05)
    check("recompute revision pct", abs(2 / 120 * 100 - 1.67) < 0.01)
    check("recompute implied ESAW employed 2023",
          abs(26113 / 744.09 * 100000 - 3509387.3) < 1.0, 26113 / 744.09 * 100000)
    check("recompute LFS ratio 2024", abs(3455657.1 / 3751200 - 0.92121) < 1e-4)
    # 2015 cross-measure arithmetic (P2-5)
    check("recompute 2015 cross-measure -44.42",
          abs((1012.23 / 1821.24 - 1) * 100 - (-44.42)) < 0.01, (1012.23 / 1821.24 - 1) * 100)
    check("recompute 2015 understatement 2.43",
          abs(abs(-46.85 - (1012.23 / 1821.24 - 1) * 100) - 2.43) < 0.01)

    # ---- companions ----
    tp = TP.read_text(encoding="utf-8")
    for s in [AUTHOR_FIRST, COAUTHOR_CORR, ORCID_ID,
              "0000-0002-2849-2786", AUTHOR_EMAIL,
              REPO_URL,
              "Journal of Official Statistics", "5,758", "139 words", "24 references"]:
        check(f"title page has {s}", s in tp, s)

    sup = SUP.read_text(encoding="utf-8")
    for s in ["Table S7", "Panel A. Eurostat ESAW", "Panel B. Czechia against", "Panel C. Implied ESAW", "Panel D. Poisson-based", "Manuscript_en_v1_JOS.md"]:
        check(f"supp has {s}", s in sup, s)

    inn = INN.read_text(encoding="utf-8")
    for s in ["Journal of Official Statistics", "37/40", "36/40", "0.6144", "54.88%", "14.32", "3,509,387"]:
        check(f"innovation file has {s}", s in inn, s)

    selfc = SELF.read_text(encoding="utf-8")
    for s in ["一句话贡献", "核心结论—证据表", "假设是否预先锁定", "不利与阴性结果", "方法复现清单", "反防御性写作五问",
              "新版手册已读（2026-12-30）", "JPH", "Journal of Official Statistics", "v1.1", "1749dcaa",
              "v1.2", "7665d52d"]:
        check(f"self-check has {s}", s in selfc, s)

    ai = AI.read_text(encoding="utf-8")
    for s in ["用途", "披露声明", "责任", "SAGE", "Manuscript_en_v1_JOS.md", "v1.1", "1749dcaa", "build_en_v1_1_JOS.py",
              "v1.2", "7665d52d", "build_en_v1_2_JOS.py"]:
        check(f"AI record has {s}", s in ai, s)

    meta["companions"] = {
        "title_page_v1": {"bytes": TP.stat().st_size, "sha256": sha(TP)},
        "supplementary_v1": {"bytes": SUP.stat().st_size, "sha256": sha(SUP)},
        "innovation": {"bytes": INN.stat().st_size, "sha256": sha(INN)},
        "self_check": {"bytes": SELF.stat().st_size, "sha256": sha(SELF)},
        "ai_record": {"bytes": AI.stat().st_size, "sha256": sha(AI)},
    }
    out = {
        "generated_at": "2026-12-31",
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["ok"]),
        "meta": meta,
        "checks": checks,
    }
    (R06 / "verify_en_v1_2_jos_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("checks:", len(checks), "failed:", out["n_failed"])
    print("meta:", json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
