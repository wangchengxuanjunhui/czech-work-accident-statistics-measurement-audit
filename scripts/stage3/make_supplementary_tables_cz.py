# -*- coding: utf-8 -*-
"""Build Supplementary Tables S1-S5 for the Czech stage 3 manuscript v0.1 from frozen stage 2 panels."""
import csv
import json
import pathlib

base = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
s2 = base / "阶段2-B-捷克工作事故统计测量审计"
s3 = base / "阶段3-B-捷克工作事故统计测量审计"
out = []
out.append("# Supplementary Tables S1-S5: Czech work accident statistics measurement audit, 2015-2025\n")
out.append("Manuscript: `Manuscript_draft_v0.1.md`. All values are derived from the frozen official sources listed in Supplementary Table S5. Rates are per 100,000 insured persons unless stated.\n")


def load(name):
    with open(s2 / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


main = load("cz_main_panel_2015_2025.csv")
cols = ["year", "accidents_all", "accidents_men", "accidents_women", "gt3_all", "gt3_men", "gt3_women",
        "severe_all", "fatal_all", "fatal_men", "fatal_women", "short_le3_all", "insured_total_k",
        "employees_k", "osvc_k", "rate_all_per100k", "rate_gt3_per100k", "rate_severe_per100k",
        "rate_fatal_per100k", "rate_all_men_per100k", "rate_all_women_per100k",
        "rate_all_employees_only_per100k", "short_share_pct", "gt3_share_pct"]
hdr = ("| Year | All accidents | All men | All women | >3-day | >3-day men | >3-day women | Severe | Fatal | "
       "Fatal men | Fatal women | <=3-day | Insured (000) | Employees (000) | Self-employed (000) | "
       "All rate | >3-day rate | Severe rate | Fatal rate | Men all rate | Women all rate | "
       "Employees-only all rate | <=3-day share (%) | >3-day share (%) |")
out.append("## Table S1. Annual panel, Czech work accidents and insured persons, 2015-2025\n")
out.append(hdr)
out.append("|---:|" + "---:|" * 23)
for r in main:
    out.append("| " + " | ".join(r[c] for c in cols) + " |")
out.append("\nNote: Counts from table 4.12 of the 2025 report (2023 fatal accidents on the revised value of 77). Insured persons from table 4.1. Rates recomputed from counts. The full 37-column panel with sex-specific insured and rate fields is in the public repository.\n")

ind = load("cz_industry_panel_2025.csv")
labels = {
    "A": "Agriculture, forestry and fishing",
    "B": "Mining and quarrying",
    "C": "Manufacturing",
    "D": "Electricity, gas, steam and air conditioning supply",
    "E": "Water supply; sewerage, waste management and remediation activities",
    "F": "Construction",
    "G": "Wholesale and retail trade; repair of motor vehicles and motorcycles",
    "H": "Transportation and storage",
    "I": "Accommodation and food service activities",
    "J": "Information and communication",
    "K": "Financial and insurance activities",
    "L": "Real estate activities",
    "M": "Professional, scientific and technical activities",
    "N": "Administrative and support service activities",
    "O": "Public administration and defence; compulsory social security",
    "P": "Education",
    "Q": "Human health and social work activities",
    "R": "Arts, entertainment and recreation",
    "S": "Other service activities",
    "U": "Activities of extraterritorial organisations and bodies",
}
out.append("## Table S2. More-than-3-day work accidents by CZ-NACE section, 2025\n")
out.append("| CZ-NACE | Section (English) | >3-day accidents | Women | Share of total (%) | Rate per 100,000 insured |")
out.append("|---|---|---:|---:|---:|---:|")
tot = 0
for r in ind:
    n = r["gt3_2025"]
    if n == "":
        out.append(f"| {r['nace']} | {labels.get(r['nace'], r['label_cz'])} | not published | not published | not published | not published |")
    else:
        tot += int(n)
        out.append(f"| {r['nace']} | {labels.get(r['nace'], r['label_cz'])} | {int(n):,} | {r['women_2025']} | {r['share_of_total_pct']} | {r['rate_per100k_insured_2025']} |")
out.append(f"| **Total** | | **{tot:,}** | **15,086** | **100.00** | |")
out.append("\nNote: Values from table 4 of the 2025 report and figure 4.16; 20 sections sum exactly to the published total of 42,541. The report's mean rate of 904 equals the recomputed >3-day mean of 903.82.\n")

sz = load("cz_size_panel_2025.csv")
out.append("## Table S3. More-than-3-day work accidents by establishment size class, 2025\n")
out.append("| Size class | >3-day accidents | Women | Share of total (%) |")
out.append("|---|---:|---:|---:|")
for r in sz:
    out.append(f"| {r['size_class']} | {int(r['gt3_2025']):,} | {r['women_2025']} | {r['share_of_total_pct']} |")
out.append("| **Total** | **42,541** | **15,086** | **100.00** |")
out.append("\nNote: Values from table 4 of the 2025 report; six classes sum exactly to 42,541.\n")

es = load("cz_esaw_comparison_2015_2024.csv")
out.append("## Table S4. ESAW and national rates, Czech Republic, 2015-2024\n")
out.append("| Year | ESAW standardised non-fatal | ESAW crude A+C-N | ESAW total non-fatal | ESAW A+C-N | National >3-day rate | National all-accident rate | ESAW/national >3-day ratio | ESAW fatal standardised | National fatal rate | Fatal gap (%) |")
out.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in es:
    gap = round((float(r["ratio_fatal_sinc_to_domestic_fatal"]) - 1) * 100, 2)
    out.append(f"| {r['year']} | {r['esaw_dge4_sinc']} | {r['esaw_dge4_acn_rt']} | {r['esaw_dge4_total_nr']} | {r['esaw_dge4_acn_nr']} | {r['domestic_gt3_rate']} | {r['domestic_all_rate']} | {r['ratio_sinc_to_domestic_gt3']} | {r['esaw_fatal_sinc']} | {r['domestic_fatal_rate']} | {gap} |")
out.append("\nNote: From Eurostat ESAW datasets hsw_n2_01, hsw_n2_02 and hsw_mi01 (frozen 29 December 2026) and the national series. The 2025 report's table 4.13 matches Eurostat for 2013-2023; ESAW 2025 is not yet published. The fatal gap is the ESAW fatal standardised rate relative to the national fatal rate.\n")

man = json.loads((s2 / "stage2_cz_source_manifest.json").read_text(encoding="utf-8"))
out.append("## Table S5. Frozen source manifest\n")
out.append("| File | Origin | Bytes | SHA-256 |")
out.append("|---|---|---:|---|")
for f in man["files"]:
    out.append(f"| {f['file']} | {f['origin']} | {f['bytes']:,} | `{f['sha256']}` |")
out.append("")

p = s3 / "Supplementary_Tables_S1_S5_Czech.md"
p.write_text("\n".join(out) + "\n", encoding="utf-8")
print("written", p, p.stat().st_size)
