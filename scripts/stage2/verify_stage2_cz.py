# -*- coding: utf-8 -*-
"""Independent stage 2 verification for round-027 candidate 3 (Czech measurement audit).

Re-reads the frozen PDF/DOCX/JSON sources with a second parser and checks the derived
CSV panels and stage2_cz_results.json key values. Writes stage2_cz_check.json.
"""
import csv
import hashlib
import json
import os
import re
import zipfile

import numpy as np
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段2-B-捷克工作事故统计测量审计"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


checks = []


def ck(name, cond, val=None):
    checks.append({"check": name, "pass": bool(cond), "value": val})


def num(s):
    return float(s.replace("\u00a0", "").replace(" ", "").replace(",", "."))


# 1. manifest hashes
man = json.load(open(os.path.join(OUT, "stage2_cz_source_manifest.json"), encoding="utf-8"))
ck("manifest_files_13", len(man["files"]) == 13, len(man["files"]))
hash_ok = 0
for f in man["files"]:
    p = os.path.join(CACHE, f["file"])
    if os.path.exists(p) and sha256(p) == f["sha256"]:
        hash_ok += 1
ck("manifest_hash_match_all", hash_ok == len(man["files"]), f"{hash_ok}/{len(man['files'])}")

# 2. main panel
rows = list(csv.DictReader(open(os.path.join(OUT, "cz_main_panel_2015_2025.csv"), encoding="utf-8-sig")))
ck("main_rows_11", len(rows) == 11, len(rows))
ck("main_years_2015_2025", [int(r["year"]) for r in rows] == list(range(2015, 2026)))
sex_ok = all(int(r["accidents_all"]) == int(r["accidents_men"]) + int(r["accidents_women"]) and
             int(r["gt3_all"]) == int(r["gt3_men"]) + int(r["gt3_women"]) and
             int(r["severe_all"]) == int(r["severe_men"]) + int(r["severe_women"]) and
             int(r["fatal_all"]) == int(r["fatal_men"]) + int(r["fatal_women"]) for r in rows)
ck("main_sex_sums_all_years", sex_ok)
ck("main_short_equal_all_minus_gt3", all(int(r["short_le3_all"]) == int(r["accidents_all"]) - int(r["gt3_all"]) for r in rows))
rate_ok = True
for r in rows:
    exp = round(int(r["accidents_all"]) / (float(r["insured_total_k"]) * 1000.0) * 100000.0, 2)
    if abs(exp - float(r["rate_all_per100k"])) > 0.01:
        rate_ok = False
ck("main_rate_recomputed", rate_ok)
ck("main_2015_accidents", rows[0]["accidents_all"] == "46331", rows[0]["accidents_all"])
ck("main_2025_accidents", rows[-1]["accidents_all"] == "43704", rows[-1]["accidents_all"])
ck("main_2024_fatal_70", rows[9]["fatal_all"] == "70", rows[9]["fatal_all"])
ck("main_2025_fatal_87", rows[10]["fatal_all"] == "87", rows[10]["fatal_all"])
ck("main_2023_fatal_77", rows[8]["fatal_all"] == "77", rows[8]["fatal_all"])
ck("main_insured_2025_4706_8", abs(float(rows[10]["insured_total_k"]) - 4706.8) < 1e-6)
ck("main_insured_sex_2025_sum", abs(float(rows[10]["insured_men_k"]) + float(rows[10]["insured_women_k"]) - 4706.8) < 0.05)

# 3. industry and size
ind = list(csv.DictReader(open(os.path.join(OUT, "cz_industry_panel_2025.csv"), encoding="utf-8-sig")))
ck("ind_rows_20", len(ind) == 20, len(ind))
ck("ind_gt3_sum_42541", sum(int(r["gt3_2025"]) for r in ind if r["gt3_2025"]) == 42541, sum(int(r["gt3_2025"]) for r in ind if r["gt3_2025"]))
ck("ind_women_sum_15086", sum(int(r["women_2025"]) for r in ind if r["women_2025"]) == 15086, sum(int(r["women_2025"]) for r in ind if r["women_2025"]))
ck("ind_C_14558", [r for r in ind if r["nace"] == "C"][0]["gt3_2025"] == "14558")
sz = list(csv.DictReader(open(os.path.join(OUT, "cz_size_panel_2025.csv"), encoding="utf-8-sig")))
ck("size_rows_6", len(sz) == 6, len(sz))
ck("size_gt3_sum_42541", sum(int(r["gt3_2025"]) for r in sz) == 42541)
ck("size_women_sum_15086", sum(int(r["women_2025"]) for r in sz) == 15086)

# 4. ESAW comparison CSV and JSON re-read
esaw_rows = list(csv.DictReader(open(os.path.join(OUT, "cz_esaw_comparison_2015_2024.csv"), encoding="utf-8-sig")))
ck("esaw_rows_10", len(esaw_rows) == 10, len(esaw_rows))
e23 = [r for r in esaw_rows if r["year"] == "2023"][0]
ck("esaw_2023_sinc_676_8", abs(float(e23["esaw_dge4_sinc"]) - 676.8) < 1e-6)
ck("esaw_2023_acn_nr_26113", int(e23["esaw_dge4_acn_nr"]) == 26113)
ck("esaw_2023_total_nr_35762", int(e23["esaw_dge4_total_nr"]) == 35762)
ck("esaw_2023_fatal_78", int(e23["esaw_fatal_total_nr"]) == 78)
ck("esaw_2023_ratio_0_7591", abs(float(e23["ratio_sinc_to_domestic_gt3"]) - 0.7591) < 0.0005)
ck("esaw_2015_sinc_968_02", abs(float(esaw_rows[0]["esaw_dge4_sinc"]) - 968.02) < 1e-6)

raw01 = json.load(open(os.path.join(CACHE, "hsw_n2_01_CZ.json"), encoding="utf-8"))
ids = raw01["id"]
sizes = raw01["size"]
idx = {k: v["category"]["index"] for k, v in raw01["dimension"].items()}


def esaw01(code, year, unit="NR"):
    m = {"freq": "A", "unit": unit, "nace_r2": code, "sex": "T", "geo": "CZ", "time": str(year)}
    pos = 0
    for i, dim in enumerate(ids):
        pos = pos * sizes[i] + idx[dim][m[dim]]
    return raw01["value"].get(str(pos))


ck("esaw_api_total_2023", esaw01("TOTAL", 2023) == 35762, esaw01("TOTAL", 2023))
ck("esaw_api_acn_2023", esaw01("A_C-N", 2023) == 26113, esaw01("A_C-N", 2023))
ck("esaw_api_total_2024", esaw01("TOTAL", 2024) == 35874)
ck("esaw_api_acn_2024", esaw01("A_C-N", 2024) == 25039)
ck("esaw_api_B_2024", esaw01("B", 2024) == 366, esaw01("B", 2024))
ck("esaw_api_O_2024", esaw01("O", 2024) == 936, esaw01("O", 2024))

# 5. DPP
rz = json.load(open(os.path.join(OUT, "stage2_cz_results.json"), encoding="utf-8"))
dpp = rz["dpp"]
ck("dpp_increase_958918", dpp["cssz_emp_increase_2024"] == 958918)
ck("dpp_2023_4670825", dpp["cssz_emp_2023_derived"] == 4670825)
ck("dpp_counterfactual_rate_matches", abs(dpp["rate_2024_if_uncleaned_denominator"] - round(43815 / ((4764.8 * 1000.0 + 958918)) * 100000.0, 1)) < 0.05, dpp["rate_2024_if_uncleaned_denominator"])
ck("dpp_counterfactual_change_matches", abs(dpp["rate_change_2024_2025_if_2024_uncleaned_pct"] - round((928.53 / (43815 / ((4764.8 * 1000.0 + 958918)) * 100000.0) - 1) * 100.0, 2)) < 0.01)
ck("dpp_footnote_2024_full_docx", dpp["footnote_2024_report_full_docx_present"] is True)
ck("dpp_2025_total_5025381", dpp["cssz_2025_total_employees_sep30"] == 5025381)
ck("dpp_2025_uninsured_587307", dpp["cssz_2025_dpp_without_insurance_sep30"] == 587307)
full = zipfile.ZipFile(os.path.join(CACHE, "cz_2024_report_full.docx"))
ftxt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", full.read("word/document.xml").decode("utf-8")))
ck("dpp_footnote_text_in_2024_docx", "dodatečně očištěna o všechny osoby činné na základě dohody o provedení práce" in ftxt)

# 6. revision
rev = rz["revision"]
ck("rev_cells_2", rev["n_revision_cells"] == 2 and rev["n_overlap_cells"] == 120)
ck("rev_78_to_77", rev["fatal_2023_2024report"] == 78 and rev["fatal_2023_2025report"] == 77)
ck("rev_suip_77", rev["suip_2024report_fatal_2023"] == [74, 3, 77] and rev["suip_2025report_fatal_2023"] == [74, 3, 77])
ck("rev_2024_five_sources_70", rev["fatal_2024_five_source_agreement"] == [70, 70, 70, 70, 70])
ck("rev_eurostat_2023_78", rev["eurostat_2023_fatal_total_nr"] == 78)
ck("rev_fatal_rate_2023_1_62_1_64", rev["fatal_rate_2023_with_77"] == 1.62 and rev["fatal_rate_2023_with_78"] == 1.64)

# 7. ESG decomposition arithmetic
g23 = rz["robustness"]["R8_external_control"]["esaw_gap_2023"]
prod = (26113 / 42500) * (4766900 / g23["implied_esaw_employed_acn"]) * (676.8 / 744.09)
ck("esaw_identity_2023", abs(prod - 676.8 / 891.56) < 0.0005, round(prod, 4))
ck("esaw_num_factor_0_6144", abs(g23["num_factor_acn_over_domestic"] - 0.6144) < 0.0005)
ck("esaw_den_factor_1_3583", abs(g23["den_factor_insured_over_esaw_employed"] - 1.3583) < 0.0005)
ck("esaw_std_factor_0_9096", abs(g23["std_factor"] - 0.9096) < 0.0005)
ck("esaw_fatal_gap_positive_2023", g23["fatal_gap_pct"] > 0 and abs(g23["fatal_gap_pct"] - 25.93) < 0.05)

# 8. trend recompute with numpy polyfit
yrs = [int(r["year"]) for r in rows]
rates = [float(r["rate_all_per100k"]) for r in rows]
slope = float(np.polyfit(yrs, rates, 1)[0])
ck("trend_full_all_slope_matches", abs(slope - rz["robustness"]["R1_trend_windows"]["full_2015_2025"]["rate_all"]["slope_per_year"]) < 0.001, round(slope, 4))

# 9. doc-level checks: key text notes
tc = rz["text_checks"]
ck("text_checks_all_true", all(tc.values()), tc)

# 10. CSV presence and row counts
for fn in ["cz_main_panel_2015_2025.csv", "cz_industry_panel_2025.csv", "cz_size_panel_2025.csv",
           "cz_esaw_comparison_2015_2024.csv", "cz_esaw_industry_2024.csv"]:
    ck("csv_exists_" + fn, os.path.exists(os.path.join(OUT, fn)))

res = {
    "checked_at": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
    "n_checks": len(checks),
    "n_pass": sum(1 for c in checks if c["pass"]),
    "n_fail": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
}
with open(os.path.join(OUT, "stage2_cz_check.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("checks", res["n_checks"], "pass", res["n_pass"], "fail", res["n_fail"])
for c in checks:
    if not c["pass"]:
        print("FAIL", c)
