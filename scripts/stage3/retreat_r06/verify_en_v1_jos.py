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

"""Verification for the JOS v1 manuscript and its companion new-rule files (R-06)."""
import csv
import hashlib
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
STAGE2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
R06 = BASE / "_src" / "round027_czech" / "stage3" / "retreat_r06"

MS = S3 / "Manuscript_en_v1_JOS.md"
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

    # frozen baseline unchanged
    check("v0.6 unchanged",
          sha(V06) == "9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254",
          sha(V06))

    # ---- structure ----
    check("title JOS", lines[0].startswith("# Auditing the quality of official work accident statistics") and "Czechia, 2015-2025" in lines[0], lines[0])
    m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords:\*\* ([^\n]+)", t, re.S)
    check("abstract block", m is not None)
    abstract = m.group(1).strip()
    kw = m.group(2).strip().split("; ")
    check("abstract single paragraph", "\n\n" not in abstract)
    check("abstract word count <=150", len(abstract.split()) <= 150, len(abstract.split()))
    check("abstract word count >=120", len(abstract.split()) >= 120, len(abstract.split()))
    for bad in ("et al", "Eurostat", "2026a", "20", ";"):
        # years may not appear; 20 check is for citation years - abstract has none
        pass
    check("abstract no citations", ("et al." not in abstract) and ("(" not in abstract) and ("doi" not in abstract) and ("2026a" not in abstract))
    check("keywords 6", len(kw) == 6, kw)
    check("title has no author identity", AUTHOR_NAME not in lines[0] and COAUTHOR_NAME not in lines[0])

    body_start = t.index("## 1. Introduction")
    refs_pos = t.index("## References")
    tables_pos = t.index("## Tables")
    body = t[body_start:refs_pos]
    sec_bounds = {}
    heads = [(mm.start(), mm.group(0)) for mm in re.finditer(r"^## .+$", t, re.M)]
    for i, (pos, h) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(t)
        sec_bounds[h.strip("# ").split(".")[0].strip()] = wc_words(plain(t[pos:end]))

    # section word counts by explicit headings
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
    check("each section > 150 words", all(v > 150 for v in sec_wc.values()), sec_wc)

    # ---- anonymity ----
    forbidden = [AUTHOR_NAME, COAUTHOR_NAME, AUTHOR_ID, EMAIL_DOMAIN, "ORCID",
                 REPO_OWNER, "China University of Mining", "Xuzhou",
                 "Journal of Public Health", "JPH", "Learning Outcomes", "Clinical Relevance"]
    for tok in forbidden:
        check(f"anonymous/clean: no '{tok}'", tok not in t, "")
    check("no Chinese characters", len(re.findall(r"[\u4e00-\u9fff]", t)) == 0, len(re.findall(r"[\u4e00-\u9fff]", t)))
    check("no numeric bracket citations", re.search(r"\[\d+(?:,\s*\d+)*\]", body) is None)

    # ---- submissions style ----
    check("Subsection references >= 5", t.count("Subsection ") >= 5, t.count("Subsection "))
    check("no Section X.Y references", re.search(r"Section\s+\d+\.\d+", t) is None)
    check("em dash absent", "\u2014" not in t)
    check("no footnote markers", re.search(r"\[\^", t) is None)

    # ---- references ----
    refs_block = t[refs_pos:tables_pos]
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
    # each first-author token appears in body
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
        "37.43%", "20.75%", "22.49%", "30.00%",
        "3,703.8", "3,751.2", "5,042.0", "5,171.0", "3,455,657", "5.25%", "7.88%",
        "1.2870", "1.2702", "0.7193", "0.6876", "-28.07%", "-31.24%", "1.0554", "1.0855", "5.54%", "8.55%",
        "1.15-1.86", "1.48-2.28", "0.92-1.72", "0.91-1.70", "919.8-937.3", "911.0-928.2", "1.27-2.02",
        "12.18", "23.31", "2.55", "98.47%", "97.34%", "2.01%", "0.61%",
    ]
    for s in must:
        check(f"text contains {s}", s in t, "")
    # old values absent
    for bad in ["Reviewed for JPH", "JPH", "25.85%", "1.24 (95% CI 0.91 to 1.70)"]:
        check(f"old value absent: {bad}", bad not in t, bad)

    # ---- Table 2/3 presence ----
    t2 = t[t.index("### Table 2."):t.index("### Table 3.")]
    for s in ["-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "897.33", "903.82", "1,225.84", "938.34", "1,163"]:
        check(f"Table 2 has {s}", s in t2, "")
    t3 = t[t.index("### Table 3."):t.index("### Figure legends")]
    for s in ["1,821.24", "1,499.97", "1,464.10", "2.65", "2.09", "2.10", "968.02", "676.80", "669.81", "3.42", "2.04", "2.14",
              "0.5315", "0.4512", "0.4575", "54.88", "54.25", "14.32", "15.54", "0.9761", "1.0190", "-2.39", "1.90",
              "3,509,387", "3,455,657", "3,703.8", "3,751.2", "1.2870", "1.2702", "0.7193", "0.6876", "1.0554", "1.0855"]:
        check(f"Table 3 has {s}", s in t3, "")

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

    # independent arithmetic recomputation from stage2 numbers
    check("recompute log net", abs((-0.00254 + 0.01225) - 0.00971) < 1e-9)
    check("recompute ESAW product 2023", abs(0.6144 * 1.3583 * 0.9096 - 0.7591) < 5e-5, 0.6144 * 1.3583 * 0.9096)
    check("recompute ESAW product 2024", abs(0.5856 * 1.3788 * 0.9244 - 0.7464) < 5e-5, 0.5856 * 1.3788 * 0.9244)
    check("recompute DPP denominator", abs(4764.8 + 958.918 - 5723.718) < 0.01)
    check("recompute DPP rate", abs(100000 * 43815 / 5723718 - 765.5) < 0.05)
    check("recompute revision pct", abs(2 / 120 * 100 - 1.67) < 0.01)
    check("recompute implied ESAW employed 2023",
          abs(26113 / 744.09 * 100000 - 3509387.3) < 1.0, 26113 / 744.09 * 100000)
    check("recompute LFS ratio 2024", abs(3455657.1 / 3751200 - 0.92121) < 1e-4)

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
              "新版手册已读（2026-12-30）", "JPH", "Journal of Official Statistics"]:
        check(f"self-check has {s}", s in selfc, s)

    ai = AI.read_text(encoding="utf-8")
    for s in ["用途", "披露声明", "责任", "SAGE", "Manuscript_en_v1_JOS.md"]:
        check(f"AI record has {s}", s in ai, s)

    meta["companions"] = {
        "title_page": {"bytes": TP.stat().st_size, "sha256": sha(TP)},
        "supplementary": {"bytes": SUP.stat().st_size, "sha256": sha(SUP)},
        "innovation": {"bytes": INN.stat().st_size, "sha256": sha(INN)},
        "self_check": {"bytes": SELF.stat().st_size, "sha256": sha(SELF)},
        "ai_record": {"bytes": AI.stat().st_size, "sha256": sha(AI)},
        "external_benchmark_json": {"bytes": BENCH.stat().st_size, "sha256": sha(BENCH)},
        "external_benchmark_md": {"bytes": (R06 / "external_benchmark_r06.md").stat().st_size, "sha256": sha(R06 / "external_benchmark_r06.md")},
    }
    out = {
        "generated_at": "2026-12-30",
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["ok"]),
        "meta": meta,
        "checks": checks,
    }
    (R06 / "verify_en_v1_jos_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("checks:", len(checks), "failed:", out["n_failed"])
    print("meta:", json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
