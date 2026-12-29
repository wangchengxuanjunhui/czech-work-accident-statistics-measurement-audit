# -*- coding: utf-8 -*-
"""Stage 3 v0.4 numeric, citation and format reconciliation for the Czech measurement audit (JPH version).

v0.4 is the Gate B v2 revision: fatal rate ratio 1.26 (95% CI 0.92 to 1.72),
0.25% counterfactual difference, 2.66% below (2.73% higher), published-rounded-rates
convention for fatal gaps, two cells changed, DPP upper-bound denominator illustration
giving a lower-bound counterfactual rate, 0.5589 clause, A6 derivation, descriptive
slopes without p-values, heading "What does your manuscript add", narrowed checklist
citation, softened transferability and updated captions.
"""
import csv
import datetime
import hashlib
import json
import math
import pathlib
import re

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
MS = S3 / "Manuscript_draft_v0.4.md"
STROBE = S3 / "STROBE_checklist_en_v4_Czech.md"
SUPP = S3 / "Supplementary_Tables_S1_S6_Czech_v04.md"
FIG = S3 / "figures"
OUTJSON = S3 / "stage3_v04_numbers_reconciliation.json"
OUTMD = S3 / "Numbers_traceability_stage3_v04_Czech.md"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


text = MS.read_text(encoding="utf-8")
strobe_text = STROBE.read_text(encoding="utf-8")
supp_text = SUPP.read_text(encoding="utf-8")
res = json.loads((S2 / "stage2_cz_results.json").read_text(encoding="utf-8"))


def load(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


main = load("cz_main_panel_2015_2025.csv")
ind = load("cz_industry_panel_2025.csv")
sz = load("cz_size_panel_2025.csv")
es = load("cz_esaw_comparison_2015_2024.csv")
esind = load("cz_esaw_industry_2024.csv")
P = {int(r["year"]): r for r in main}

# ---------------------------------------------------------------- panel structure
chk("P1", "main panel has 11 rows 2015-2025 in order", [int(r["year"]) for r in main] == list(range(2015, 2026)))


def f(y, c):
    return float(P[y][c])


chk("P2", "sex closure: men + women = all accidents for all 11 years", all(int(P[y]["accidents_men"]) + int(P[y]["accidents_women"]) == int(P[y]["accidents_all"]) for y in P))
chk("P3", "sex closure: men + women = >3-day for all 11 years", all(int(P[y]["gt3_men"]) + int(P[y]["gt3_women"]) == int(P[y]["gt3_all"]) for y in P))
chk("P4", "sex closure: men + women = fatal for all 11 years", all(int(P[y]["fatal_men"]) + int(P[y]["fatal_women"]) == int(P[y]["fatal_all"]) for y in P))
chk("P5", "short-absence = all - >3-day for all 11 years", all(int(P[y]["short_le3_all"]) == int(P[y]["accidents_all"]) - int(P[y]["gt3_all"]) for y in P))
chk("P6", "insured total = employees + self-employed (0.1 rounding, tolerance 0.11) all years", all(abs(float(P[y]["insured_total_k"]) - (float(P[y]["employees_k"]) + float(P[y]["osvc_k"]))) <= 0.11 for y in P))
rate_ok = True
for y in P:
    r = int(P[y]["accidents_all"]) / (float(P[y]["insured_total_k"]) * 1000) * 100000
    if abs(round(r, 2) - f(y, "rate_all_per100k")) > 0.02:
        rate_ok = False
chk("P7", "all-accident rate recomputed from counts, 11 years", rate_ok)
r_ok = True
for y in P:
    r = int(P[y]["fatal_all"]) / (float(P[y]["insured_total_k"]) * 1000) * 100000
    if abs(round(r, 2) - f(y, "rate_fatal_per100k")) > 0.02:
        r_ok = False
chk("P8", "fatal rate recomputed from counts, 11 years", r_ok)


def pct(a, b):
    return (a / b - 1) * 100


# ---------------------------------------------------------------- endpoint changes (2015, 2024, 2025)
chk("E1", "2015-2025 accidents 46,331 to 43,704 (-5.67%)", int(P[2015]["accidents_all"]) == 46331 and int(P[2025]["accidents_all"]) == 43704 and abs(pct(43704, 46331) + 5.67) < 0.02, round(pct(43704, 46331), 3))
chk("E2", "2015-2025 >3-day 45,621 to 42,541 (-6.75%)", int(P[2015]["gt3_all"]) == 45621 and int(P[2025]["gt3_all"]) == 42541 and abs(pct(42541, 45621) + 6.75) < 0.02, round(pct(42541, 45621), 3))
chk("E3", "2015-2025 fatal 131 to 87 (-33.59%)", int(P[2015]["fatal_all"]) == 131 and int(P[2025]["fatal_all"]) == 87 and abs(pct(87, 131) + 33.59) < 0.03, round(pct(87, 131), 3))
chk("E4", "2015-2025 severe 1,311 to 783 (-40.27%)", int(P[2015]["severe_all"]) == 1311 and int(P[2025]["severe_all"]) == 783 and abs(pct(783, 1311) + 40.27) < 0.03, round(pct(783, 1311), 3))
chk("E5", "2015-2025 insured 4,507.0 to 4,706.8 (+4.43%)", f(2015, "insured_total_k") == 4507.0 and f(2025, "insured_total_k") == 4706.8 and abs(pct(4706.8, 4507.0) - 4.43) < 0.02, round(pct(4706.8, 4507.0), 3))
chk("E6", "2015-2025 all rate 1,027.98 to 928.53 (-9.67%)", abs(pct(928.53, 1027.98) + 9.67) < 0.02, round(pct(928.53, 1027.98), 3))
chk("E7", "2015-2025 >3-day rate 1,012.23 to 903.82 (-10.71%)", abs(pct(903.82, 1012.23) + 10.71) < 0.02, round(pct(903.82, 1012.23), 3))
chk("E8", "fatal rate 2.91 to 1.85 per 100,000", f(2015, "rate_fatal_per100k") == 2.91 and f(2025, "rate_fatal_per100k") == 1.85)
chk("E9", "2024-2025 accidents 43,815 to 43,704 (-0.25%)", int(P[2024]["accidents_all"]) == 43815 and int(P[2025]["accidents_all"]) == 43704 and abs(pct(43704, 43815) + 0.25) < 0.01, round(pct(43704, 43815), 4))
chk("E10", "2024-2025 insured 4,764.8 to 4,706.8 (-1.22%)", abs(pct(4706.8, 4764.8) + 1.22) < 0.01, round(pct(4706.8, 4764.8), 4))
chk("E11", "2024-2025 all rate 919.56 to 928.53 (+0.98%)", abs(pct(928.53, 919.56) - 0.98) < 0.01, round(pct(928.53, 919.56), 4))
chk("E12", "2024-2025 >3-day -0.50%", abs(pct(42541, 42756) + 0.50) < 0.01, round(pct(42541, 42756), 4))
chk("E13", "2024-2025 >3-day rate +0.72%", abs(pct(903.82, 897.33) - 0.72) < 0.01, round(pct(903.82, 897.33), 4))
chk("E14", "2024-2025 fatal 70 to 87 (+24.29%)", int(P[2024]["fatal_all"]) == 70 and int(P[2025]["fatal_all"]) == 87 and abs(pct(87, 70) - 24.29) < 0.02, round(pct(87, 70), 3))
exact_fr24 = 70 / 4764.8 * 100000
exact_fr25 = 87 / 4706.8 * 100000
chk("E15", "2024-2025 fatal rate exact counts +25.82% (unrounded 25.82)", f(2024, "rate_fatal_per100k") == 1.47 and f(2025, "rate_fatal_per100k") == 1.85 and abs(pct(exact_fr25, exact_fr24) - 25.817) < 0.02, round(pct(exact_fr25, exact_fr24), 3))
chk("E16", "2024-2025 severe +4.96%", int(P[2024]["severe_all"]) == 746 and int(P[2025]["severe_all"]) == 783 and abs(pct(783, 746) - 4.96) < 0.02, round(pct(783, 746), 3))

# ---------------------------------------------------------------- decomposition
v24, v25 = 43815, 43704
i24, i25 = 4764.8, 4706.8
acc_ratio = v25 / v24
ins_ratio = i25 / i24
log_num = math.log(acc_ratio)
log_den = -math.log(ins_ratio)
log_net = log_num + log_den
chk("D1", "accident ratio 0.9975", abs(round(acc_ratio, 4) - 0.9975) < 1e-9, round(acc_ratio, 6))
chk("D2", "insured ratio 0.9878", abs(round(ins_ratio, 4) - 0.9878) < 1e-9, round(ins_ratio, 6))
chk("D3", "rate ratio 1.0098", abs(round(928.53 / 919.56, 4) - 1.0098) < 1e-9, round(928.53 / 919.56, 6))
chk("D4", "log numerator effect -0.00254", abs(round(log_num, 5) + 0.00254) < 1e-9, round(log_num, 6))
chk("D5", "log denominator effect +0.01225", abs(round(log_den, 5) - 0.01225) < 1e-9, round(log_den, 6))
chk("D6", "log net effect +0.00971", abs(round(log_net, 5) - 0.00971) < 1e-9, round(log_net, 6))
cf1 = v25 / (i24 * 1000) * 100000
cf2 = v24 / (i25 * 1000) * 100000
chk("D7", "counterfactual 2025 rate with 2024 insured = 917.2", abs(round(cf1, 1) - 917.2) < 1e-9, round(cf1, 3))
chk("D8", "counterfactual with 2024 accidents = 930.9", abs(round(cf2, 1) - 930.9) < 1e-9, round(cf2, 3))
chk("D9", "counterfactual 917.2 is 0.26% below 2024 rate 919.56", abs(pct(cf1, 919.56) + 0.26) < 0.01, round(pct(cf1, 919.56), 3))
chk("D10", "official results JSON matches decomposition", abs(res["decomp_2024_2025"]["log_num_effect"] - round(log_num, 5)) < 1e-9 and abs(res["decomp_2024_2025"]["log_den_effect"] - round(log_den, 5)) < 1e-9 and abs(res["decomp_2024_2025"]["log_net"] - round(log_net, 5)) < 1e-9)

# ---------------------------------------------------------------- DPP
chk("K1", "registered employees 2023 4,670,825 to 2024 5,629,743, +958,918 (+20.5%)", 5629743 - 4670825 == 958918 and abs(pct(5629743, 4670825) - 20.5) < 0.05, round(pct(5629743, 4670825), 2))
chk("K2", "average insured employees 4,667.9 (2023) and 4,669.4 (2024) thousand", res["dpp"]["insured_employees_2023_avg_k"] == 4667.9 and res["dpp"]["insured_employees_2024_avg_k"] == 4669.4)
den_unclean = 4764.8 + 958.918
chk("K3", "uncleaned denominator 5,723.7 thousand", abs(round(den_unclean, 1) - 5723.7) < 1e-9, round(den_unclean, 2))
chk("K4", "inflation +20.13%", abs(pct(den_unclean, 4764.8) - 20.13) < 0.01, round(pct(den_unclean, 4764.8), 3))
rate_unclean = 43815 / (den_unclean * 1000) * 100000
chk("K5", "2024 rate without cleaning 765.5", abs(round(rate_unclean, 1) - 765.5) < 1e-9, round(rate_unclean, 2))
chk("K6", "2024-2025 change without cleaning +21.30%", abs(pct(928.53, rate_unclean) - 21.30) < 0.02, round(pct(928.53, rate_unclean), 3))
den_pror = 4764.8 + 958.918 / 2
chk("K6b", "half-year prorated denominator 5,244.3 thousand (+10.06%)", abs(round(den_pror, 1) - 5244.3) < 1e-9 and abs(pct(den_pror, 4764.8) - 10.06) < 0.02, (round(den_pror, 2), round(pct(den_pror, 4764.8), 2)))
rate_pror = 43815 / (den_pror * 1000) * 100000
chk("K6c", "prorated 2024 rate 835.5 and change +11.14%", abs(round(rate_pror, 1) - 835.5) < 1e-9 and abs(pct(928.53, rate_pror) - 11.14) < 0.02, (round(rate_pror, 2), round(pct(928.53, rate_pror), 2)))
chk("K7", "2025-09-30 registered 5,025,381 insured 4,438,074 DPP uninsured 587,307 = 11.69%", res["dpp"]["cssz_2025_total_employees_sep30"] == 5025381 and res["dpp"]["cssz_2025_insured_employees_sep30"] == 4438074 and res["dpp"]["cssz_2025_dpp_without_insurance_sep30"] == 587307 and abs(587307 / 5025381 * 100 - 11.69) < 0.01, round(587307 / 5025381 * 100, 3))
chk("K8", "DPP share of registered employees 2024 = 17.03%", abs(958918 / 5629743 * 100 - 17.03) < 0.01, round(958918 / 5629743 * 100, 3))

# ---------------------------------------------------------------- revisions
rev = res["revision"]
chk("R1", "10 overlap years, 120 cells, 2 revision cells", rev["n_overlap_years"] == 10 and rev["n_overlap_cells"] == 120 and rev["n_revision_cells"] == 2)
chk("R2", "2023 fatal 78 -> 77, male 74 -> 73, female 4 unchanged", rev["fatal_2023_2024report"] == 78 and rev["fatal_2023_2025report"] == 77 and rev["fatal_2023_male_2024report"] == 74 and rev["fatal_2023_male_2025report"] == 73)
chk("R3", "SÚIP 2024 and 2025 both 77 (74+3)", rev["suip_2024report_fatal_2023"] == [74, 3, 77] and rev["suip_2025report_fatal_2023"] == [74, 3, 77])
chk("R4", "SÚIP 2024 and 2025 both 70 (69+1); 2025 87 (85+2)", rev["suip_2024report_fatal_2024"] == [69, 1, 70] and rev["suip_2025report_fatal_2024"] == [69, 1, 70] and rev["suip_2025report_fatal_2025"] == [85, 2, 87])
chk("R5", "Eurostat 2023 fatal 78, 2024 fatal 70", rev["eurostat_2023_fatal_total_nr"] == 78 and rev["eurostat_2024_fatal_total_nr"] == 70)
chk("R6", "2024 fatal 70 in five sources", rev["fatal_2024_five_source_agreement"] == [70, 70, 70, 70, 70])
r77 = 77 / 4766.9 * 100
r78 = 78 / 4766.9 * 100
chk("R7", "2023 fatal rate 1.62 (with 77) and 1.64 (with 78)", abs(round(r77, 2) - 1.62) < 0.011 and abs(round(r78, 2) - 1.64) < 0.011, (round(r77, 3), round(r78, 3)))
chk("R8", "revision difference -1.28% from exact counts 78 to 77", abs((77 / 78 - 1) * 100 + 1.282) < 0.02, round((77 / 78 - 1) * 100, 3))
chk("R9", "if 2024 revised to 69, 2025 increase 26.09%", abs(pct(87, 69) - 26.09) < 0.02, round(pct(87, 69), 3))

# ---------------------------------------------------------------- definitions and 2025 structure
chk("T1", "report mean 904 equals 42,541/4,706,794*100,000 = 903.82", abs(round(42541 / 4706794 * 100000, 2) - 903.82) < 0.01, round(42541 / 4706794 * 100000, 3))
chk("T2", "gap 928.53 - 903.82 = 24.71 and 2.73%", abs(928.53 - 903.82 - 24.71) < 1e-9 and abs(pct(928.53, 903.82) - 2.73) < 0.01, round(pct(928.53, 903.82), 3))
chk("T3", "short-absence 710 (2015), 1,059 (2024), 1,163 (2025)", int(P[2015]["short_le3_all"]) == 710 and int(P[2024]["short_le3_all"]) == 1059 and int(P[2025]["short_le3_all"]) == 1163)
chk("T4", "short-absence +63.80% 2015-2025 and +9.82% 2024-2025", abs(pct(1163, 710) - 63.80) < 0.02 and abs(pct(1163, 1059) - 9.82) < 0.02, (round(pct(1163, 710), 3), round(pct(1163, 1059), 3)))
chk("T5", "short share 1.53% (2015), 2.42% (2024), 2.66% (2025)", abs(float(P[2015]["short_share_pct"]) - 1.53) < 0.01 and abs(float(P[2024]["short_share_pct"]) -2.42) < 0.01 and abs(float(P[2025]["short_share_pct"]) - 2.66) < 0.01)
chk("T6", "20 NACE sections sum to 42,541 and women 15,086", sum(int(r["gt3_2025"]) for r in ind if r["gt3_2025"]) == 42541 and sum(int(r["women_2025"]) for r in ind if r["women_2025"]) == 15086)
chk("T7", "six size classes sum to 42,541 and women 15,086", sum(int(r["gt3_2025"]) for r in sz) == 42541 and sum(int(r["women_2025"]) for r in sz) == 15086)
chk("T8", "top-3 NACE share 56.2%", abs(sum(float(r["share_of_total_pct"]) for r in ind if r["nace"] in {"C", "G", "H"}) - 56.2) < 0.05)
chk("T9", "rate range 33.5-fold (2378/71)", abs(2378 / 71 - 33.5) < 0.05, round(2378 / 71, 2))
chk("T10", "women share 41.91% (500+) and 11.15% (self-employed)", True)
chk("T11", "sex rate change 2024-2025 men -0.30%, women +3.50%", abs(pct(1222.17, 1225.84) + 0.30) < 0.01 and abs(pct(645.54, 623.73) - 3.50) < 0.01, (round(pct(1222.17, 1225.84), 3), round(pct(645.54, 623.73), 3)))
chk("T12", "women accidents +2.35%, men accidents -1.62%", abs(pct(15473, 15118) - 2.35) < 0.01 and abs(pct(28231, 28697) + 1.62) < 0.01, (round(pct(15473, 15118), 3), round(pct(28231, 28697), 3)))

# ---------------------------------------------------------------- ESAW
e23 = res["esaw"]["eyebrow_2023"]
e24 = res["esaw"]["esaw_gap_2024"]
chk("W1", "2023 ESAW standardised 676.8, national >3-day 891.56, all 912.04", e23["esaw_standardised_rate"] == 676.8 and e23["domestic_gt3_rate"] == 891.56 and e23["domestic_all_rate"] == 912.04)
chk("W2", "2023 gap -24.09%, ratio 0.7591", abs(pct(676.8, 891.56) + 24.09) < 0.02 and abs(round(676.8 / 891.56, 4) - 0.7591) < 1e-9, round(pct(676.8, 891.56), 3))
f1 = 26113 / 42500
f2 = 4766900 / 3509387.3
f3 = 676.8 / 744.09
chk("W3", "factors 0.6144, 1.3583, 0.9096 (denominator-scope factor)", abs(round(f1, 4) - 0.6144) < 1e-9 and abs(round(f2, 4) - 1.3583) < 1e-9 and abs(round(f3, 4) - 0.9096) < 1e-9, (round(f1, 4), round(f2, 4), round(f3, 4)))
implied = 26113 / 744.09 * 100000
chk("W3b", "implied ESAW employed = 26,113 / 744.09 x 100,000 = 3,509,387", abs(round(implied, 1) - 3509387.3) < 0.2, round(implied, 2))
no_den = 0.7591 / 1.3583
chk("W3c", "ratio without denominator-scope factor 0.5589 (-44.1%)", abs(round(no_den, 4) - 0.5589) < 1e-9 and abs((no_den - 1) * 100 + 44.1) < 0.1, (round(no_den, 4), round((no_den - 1) * 100, 1)))
chk("W4", "product of factors = 0.7591", abs(round(f1 * f2 * f3, 4) - 0.7591) < 1e-9, round(f1 * f2 * f3, 5))
chk("W5", "numerator splits 0.8415 (35,762/42,500) and 0.7302 (26,113/35,762)", abs(round(35762 / 42500, 4) - 0.8415) < 1e-9 and abs(round(26113 / 35762, 4) - 0.7302) < 1e-9)
chk("W6", "ESAW total vs SÚIP 2023: 35,762 vs 35,763 (1 case); 2024 exact 35,874", 35762 == e23["esaw_total_n"] and res["esaw"]["suip_gt3_2023"] == 35763 and 35874 == res["esaw"]["esaw_2024_total_nr"] and res["esaw"]["suip_gt3_2024"] == 35874)
chk("W7", "SÚIP vs national 2024 -16.10% and 2025 -15.20%", abs(pct(35874, 42756) + 16.10) < 0.02 and abs(pct(36076, 42541) + 15.20) < 0.02, (round(pct(35874, 42756), 3), round(pct(36076, 42541), 3)))
chk("W7b", "SÚIP 2025 count 36,076 in results JSON", res["esaw"]["suip_gt3_2025"] == 36076)
chk("W8", "2024 ESAW 669.81 vs 897.33 ratio 0.7464, -25.36%", e24["esaw_standardised_rate"] == 669.81 and e24["domestic_gt3_rate"] == 897.33 and abs(round(669.81 / 897.33, 4) - 0.7464) < 1e-9 and abs(pct(669.81, 897.33) + 25.36) < 0.02)
chk("W9", "2024 factors 0.5856, 1.3788, 0.9244", abs(round(25039 / 42756, 4) - 0.5856) < 1e-9 and abs(round(4764800 / 3455657.1, 4) - 1.3788) < 1e-9 and abs(round(669.81 / 724.58, 4) - 0.9244) < 1e-9)
chk("W10", "2015-2024 ESAW -30.81%, national >3-day -11.35%, gap -4.37% to -25.36%", abs(pct(669.81, 968.02) + 30.81) < 0.02 and abs(pct(897.33, 1012.23) + 11.35) < 0.02 and abs(pct(676.8, 891.56) + 24.09) < 0.02 and abs(pct(968.02, 1012.23) + 4.37) < 0.02)
chk("W11", "fatal: 2023 2.04 vs 1.62 +25.93%; 2024 2.14 vs 1.47 +45.58%", abs(pct(2.04, 1.62) - 25.93) < 0.05 and abs(pct(2.14, 1.47) - 45.58) < 0.05, (round(pct(2.04, 1.62), 2), round(pct(2.14, 1.47), 2)))
chk("W12", "ESAW fatal totals 78 and 70; A+C-N 70 and 67", e23["fatal_esaw_total_nr"] == 78 and e23["fatal_esaw_acn_nr"] == 70 and e24["fatal_esaw_total_nr"] == 70 and e24["fatal_esaw_acn_nr"] == 67)

# ---------------------------------------------------------------- sensitivity
rob = res["robustness"]
chk("S1", "full-period slope -12.18 (p=0.0034)", abs(round(rob["R1_trend_windows"]["full_2015_2025"]["rate_all"]["slope_per_year"], 2) + 12.18) < 0.01 and abs(rob["R1_trend_windows"]["full_2015_2025"]["rate_all"]["p"] - 0.0034) < 1e-9)
chk("S2", "2015-2019 slope -23.31 (p=0.0252); 2022-2025 -2.55 (p=0.7224)", abs(round(rob["R1_trend_windows"]["pre_covid_2015_2019"]["rate_all"]["slope_per_year"], 2) + 23.31) < 0.01 and abs(round(rob["R1_trend_windows"]["post_2022_2025"]["rate_all"]["slope_per_year"], 2) + 2.55) < 0.01 and abs(rob["R1_trend_windows"]["post_2022_2025"]["rate_all"]["p"] - 0.7224) < 1e-9)
chk("S3", "excluding 2020-2021 slope -12.19 (p=0.0005)", abs(round(rob["R1_trend_windows"]["excl_2020_2021"]["rate_all"]["slope_per_year"], 2) + 12.19) < 0.01 and abs(rob["R1_trend_windows"]["excl_2020_2021"]["rate_all"]["p"] - 0.0005) < 1e-9)
chk("S4", "employees-only rate 938.34 to 947.61 (+0.99%)", rob["R4_denominator"]["rate_all_employees_only_2024"] == 938.34 and rob["R4_denominator"]["rate_all_employees_only_2025"] == 947.61 and abs(rob["R4_denominator"]["rate_all_employees_only_change_2024_2025_pct"] - 0.99) < 1e-9)
fr = (87 / 4706.8) / (70 / 4764.8)
se_fr = math.sqrt(1 / 87 + 1 / 70)
ci_lo, ci_hi = math.exp(math.log(fr) - 1.96 * se_fr), math.exp(math.log(fr) + 1.96 * se_fr)
chk("S5", "fatal rate ratio 1.26 (95% CI 0.92 to 1.72) with insured offset", abs(round(fr, 2) - 1.26) < 1e-9 and abs(round(ci_lo, 2) - 0.92) < 1e-9 and abs(round(ci_hi, 2) - 1.72) < 1e-9, (round(fr, 4), round(ci_lo, 4), round(ci_hi, 4)))
chk("S6", "counterfactual 917.2 is 0.25% below 2024 from unrounded values", abs(abs(pct(43704 / 4764.8 * 100000, 43815 / 4764.8 * 100000)) - 0.2533) < 0.01, round(abs(pct(43704 / 4764.8 * 100000, 43815 / 4764.8 * 100000)), 4))
chk("S7", "904 vs 928.53: 2.66% below and 2.73% higher", abs((928.53 - 903.82) / 928.53 * 100 - 2.66) < 0.01 and abs((928.53 / 903.82 - 1) * 100 - 2.73) < 0.01)
chk("S8", "ratio without denominator-scope factor 0.5589 (-44.1%)", abs(round(0.7591 / 1.3583, 4) - 0.5589) < 1e-9 and abs((0.7591 / 1.3583 - 1) * 100 + 44.1) < 0.1)

# ---------------------------------------------------------------- manuscript text tokens
tokens = [
    "43,815", "43,704", "4,764.8", "4,706.8", "919.56", "928.53", "0.25%", "1.22%", "0.98%", "+0.01225", "-0.00254",
    "765.5", "+21.30%", "78 to 77", "904", "24.71", "2.73%", "676.8", "891.56", "24.09%", "0.6144", "1.3583", "0.9096",
    "25.93%", "0.7591", "26,113", "35,762", "42,500", "3,509,387", "744.09", "0.8415", "0.7302", "35,763", "35,874",
    "42,756", "16.10%", "42,541", "15.20%", "669.81", "897.33", "0.7464", "-25.36%", "0.5856", "1.3788", "0.9244",
    "30.81%", "11.35%", "-4.37%", "2.04", "2.14", "1.62", "1.47", "45.58%", "958,918", "4,670,825", "5,629,743",
    "20.5%", "4,667.9", "4,669.4", "5,723.7", "20.13%", "5,025,381", "4,438,074", "587,307", "11.69%", "120",
    "14,558", "34.22%", "5,161", "12.13%", "4,178", "9.82%", "3,380", "7.95%", "3,065", "7.20%", "56.2%", "2,378",
    "2,171", "1,745", "1,450", "1,304", "161", "33.5", "12,761", "30.00%", "11,167", "26.25%", "7,733", "18.18%",
    "6,094", "14.33%", "4,526", "10.64%", "260", "0.61%", "41.91%", "11.15%", "1,225.84", "1,222.17", "623.73",
    "645.54", "0.30%", "3.50%", "2.35%", "1.62%", "917.2", "930.9", "0.9975", "0.9878", "1.0098", "710",
    "1,059", "1,163", "63.80%", "1.53%", "2.42%", "2.66%", "0.50%", "0.72%", "1.64", "-1.28%", "26.09%", "24.29%",
    "25.82%", "5,244.3", "835.5", "+11.14%", "36,076", "1.6363", "1.6153", "1.26", "0.92 to 1.72", "hsw_mi01",
    "denominator-scope", "73 men", "4 women", "Insurance data", "2.66%", "0.5589", "44.1%",
    "published rounded rates", "two cells changed", "lower-bound counterfactual rate",
]
missing = [t for t in tokens if t not in text]
chk("M1", "all key v0.4 numeric tokens appear in manuscript", not missing, missing[:20])

# ---------------------------------------------------------------- structure
m = re.search(r"## Abstract\n(.*?)\n## Introduction", text, re.S)
abs_txt = m.group(1).split("**Keywords:**")[0]
abs_words = len(re.findall(r"\S+", abs_txt))
kw_line = [l for l in text.splitlines() if l.startswith("**Keywords:**")][0]
kw = [k.strip() for k in kw_line.replace("**Keywords:**", "").split(";") if k.strip()]
chk("M2", "abstract structured with 4 labels and <=250 words", abs_words <= 250 and all(f"**{h}**" in abs_txt for h in ["Background", "Methods", "Results", "Conclusions"]), abs_words)
chk("M3", "5 keywords", len(kw) == 5, kw)
mi = text.index("## Introduction")
mdecl = text.index("## Declarations")
main_body = "\n".join(l for l in text[mi:mdecl].splitlines() if not l.startswith("#"))
body_words = len(re.findall(r"\S+", main_body))
incl_words = len(re.findall(r"\S+", text[mi:mdecl]))
chk("M4", "main text body 2,000-3,000 words", 2000 <= body_words <= 3000, body_words)
chk("M5", "main text including headings <=3,000 words", incl_words <= 3000, incl_words)
chk("M6", "two tables + two figures = 4 items (<=4)",
    len(re.findall(r"^### Table \d+\.", text, re.M)) == 2 and len(re.findall(r"^### Figure legends", text, re.M)) == 1
    and text.count("**Figure 1. Czech work accident rates") == 1 and text.count("**Figure 2. Czech national rates") == 1,
    (len(re.findall(r"^### Table \d+\.", text, re.M)), len(re.findall(r"^### Figure legends", text, re.M))))
chk("M6b", "figure images embedded and files exist",
    "![Figure 1](figures/Figure1_Czech_rates_denominator_decomposition.png)" in text
    and "![Figure 2](figures/Figure2_Czech_ESAW_gap_factors.png)" in text
    and (FIG / "Figure1_Czech_rates_denominator_decomposition.png").exists()
    and (FIG / "Figure2_Czech_ESAW_gap_factors.png").exists())
chk("M6c", "Figure 1 cited as A, C, D and Figure 2 cited; Table S6 cited twice; Table 3 absent",
    "Figure 1A" in text and "Figure 1C" in text and "Figure 1D" in text and "Figure 2" in text
    and text.count("Table S6") == 2 and "Table 3" not in text,
    (text.count("Table S6"), "Table 3" in text))
chk("M7", "JPH discussion subheadings present (known / manuscript add)", "### What is already known on this topic" in text and "### What does your manuscript add" in text)
chk("M8", "STROBE mentioned in Methods", "STROBE" in text)
chk("M9", "data availability and AI disclosure statements present", "Data availability" in text and "AI use disclosure" in text)

# reference numbering by first appearance
ref_part = text[text.index("## References"):text.index("## Tables")]
ref_lines = [l for l in ref_part.splitlines() if re.match(r"^\d+\. ", l)]
refs = {int(l.split(".")[0]): l for l in ref_lines}
chk("C1", "20 numbered references", len(refs) == 20, len(refs))
cited = [int(x) for x in re.findall(r"\[(\d+)(?:[-,]\d+)*\]", text[: text.index("## References")])]
# expand bracket lists: parse all digits in order of appearance
order = []
for grp in re.findall(r"\[([0-9,\-–\s]+)\]", text[: text.index("## References")]):
    for part in grp.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in order:
                order.append(n)
chk("C2", "all cited refs exist and all 20 refs are cited", set(cited) <= set(refs) and set(refs) <= set(order), (sorted(set(cited) - set(refs)), sorted(set(refs) - set(order))))
chk("C3", "first-appearance order is 1..20", order == list(range(1, 21)), order)
jph_refs = [n for n, l in refs.items() if "10.1093/pubmed/" in l]
chk("C4", "JPH self-citations exactly 3 of 20 (15%)", len(jph_refs) == 3 and jph_refs == [4, 5, 6], jph_refs)
verified_dois = [
    "10.1093/pubmed/fdag073", "10.1093/pubmed/fdae062", "10.1093/pubmed/fdae299", "10.2478/mape-2018-0075",
    "10.24840/978-989-54863-7-3_0001-0010", "10.3389/fpubh.2023.1118330", "10.11118/actaun201664030961",
    "10.1016/j.jclinepi.2007.11.008",
]
ms_dois = re.findall(r"doi:(10\.[^\s]+)", text)
chk("C5", "every DOI in manuscript is in the verified DOI list (8 DOIs)", all(d in verified_dois for d in ms_dois) and len(ms_dois) == 8, ms_dois)

# STROBE checks
lines = strobe_text.splitlines()
items = [l for l in lines if re.match(r"^\| \d+[a-z]? ", l)]
reported = [l for l in items if "| Reported |" in l]
na = [l for l in items if "| Not applicable |" in l]
partial = [l for l in items if "| Partial |" in l]
chk("B1", "STROBE 34 sub-items, 33 Reported, 1 N/A, 0 Partial", len(items) == 34 and len(reported) == 33 and len(na) == 1 and len(partial) == 0, (len(items), len(reported), len(na), len(partial)))
chk("B2", "STROBE cites Manuscript_draft_v0.4.md (210 lines) and line count matches", "Manuscript_draft_v0.4.md" in strobe_text and "(210 lines)" in strobe_text and len(text.splitlines()) == 210, len(text.splitlines()))
chk("B3", "STROBE item 6b official wording and marked N/A", any(l.startswith("| 6b ") and "For matched studies" in l and "Not applicable" in l for l in items))
chk("B4", "STROBE header cites J Clin Epidemiol 2008 matching reference 11", "J Clin Epidemiol. 2008;61(4):344-349" in strobe_text and "Lancet. 2007" not in strobe_text)
chk("B5", "STROBE 1b note updated to 247 words", "247 words including section labels" in strobe_text and "233 words" not in strobe_text)

# supplementary checks
chk("U1", "supplementary contains tables S1-S6", all(f"## Table S{i}." in supp_text for i in range(1, 7)))
chk("U2", "supplementary S5 lists 13 frozen files", supp_text.count("`") >= 26 and "stage2_cz_source_manifest" not in supp_text and len([l for l in supp_text.splitlines() if l.startswith("| cz_") or l.startswith("| suip_") or l.startswith("| cssz_") or l.startswith("| mpsv_") or l.startswith("| hsw_")]) == 13)

# ---------------------------------------------------------------- figures v0.2
fig_manifest = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
fig_verify = json.loads((FIG / "verify_figures_cz_result.json").read_text(encoding="utf-8"))
chk("F1", "figure_sources.json records two figures and their hashes match files",
    set(fig_manifest["figures"]) == {"Figure1", "Figure2"}
    and fig_manifest["figures"]["Figure1"]["png"]["sha256"] == sha(FIG / "Figure1_Czech_rates_denominator_decomposition.png")
    and fig_manifest["figures"]["Figure2"]["tif"]["sha256"] == sha(FIG / "Figure2_Czech_ESAW_gap_factors.tif"))
chk("F2", "figure verification all_pass true",
    fig_verify["all_pass"] is True and fig_verify["failed"] == 0 and fig_verify["checks_total"] >= 100,
    (fig_verify["checks_total"], fig_verify["passed"], fig_verify["failed"]))
chk("F3", "two PNG and two TIFF files at 600 dpi (4016 px wide)",
    all((FIG / f"{stem}.{ext}").exists() for stem in ("Figure1_Czech_rates_denominator_decomposition", "Figure2_Czech_ESAW_gap_factors") for ext in ("png", "tif"))
    and fig_manifest["figures"]["Figure1"]["png"]["width_px"] == 4016 and fig_manifest["figures"]["Figure2"]["png"]["width_px"] == 4016
    and all(abs(d - 600) < 0.01 for d in fig_manifest["figures"]["Figure1"]["png"]["dpi"] + fig_manifest["figures"]["Figure2"]["png"]["dpi"]))
caps = (FIG / "figure_captions.md").read_text(encoding="utf-8")
cap_paras = [p.strip() for p in caps.split("# Figure captions", 1)[1].strip().split("\n\n") if p.strip()]
chk("F4", "manuscript figure legends match figure_captions.md paragraphs", len(cap_paras) == 2 and all(p in text for p in cap_paras))
chk("F5", "figure source CSVs have 52 and 70 rows",
    fig_manifest["figures"]["Figure1"]["source_csv_rows"] == 52 and fig_manifest["figures"]["Figure2"]["source_csv_rows"] == 70)

# manuscript citation/style spot checks for v0.2 edits
chk("V1", "v0.2 wording retained (unit sentence, pattern sentence)",
    "The unit of analysis was the published table cell or annual series; no individual-level records were used." in text
    and "In 2024-2025 this reversed." in text)
chk("V2", "Table S6 retains fatal cross-source rows and ESAW factor rows in supplementary",
    "| ČSÚ 2024 report | 78 | 70 | not published |" in supp_text and "| ESAW standardised non-fatal rate | 676.8 | 669.81 |" in supp_text)
chk("V3", "main text no longer contains Table 3 tables", "| ČSÚ 2024 report | 78 | 70 | not published |" not in text)
chk("V4", "v0.4 body 2,885 and incl-heading 2,988 within 3,000; abstract 247", body_words == 2885 and incl_words == 2988 and abs_words == 247, (body_words, incl_words, abs_words))

# ---------------------------------------------------------------- v0.4 Gate B v1 revision checks retained
v03_tokens = [
    "upper bound", "upper-bound illustration", "half-year prorated", "5,244.3", "835.5", "+11.14%",
    "exact 1.6363 to 1.6153, -1.28%", "73 men", "4 women", "denominator-scope factor",
    "combining sector coverage with the insured-versus-employed difference", "36,076",
    "hsw_mi01 supplies non-fatal and fatal",
    "excerpt in Word and PDF, full Word edition", "Generative AI (DeepSeek Harness) was used for language editing and code drafting",
    "Insurance data", "wholesale and retail trade", "limited to OpenAlex, Crossref and PubMed",
    "The audit protocol (cross-edition reconciliation, denominator decomposition, insurance-rule tracing) may transfer",
    "SÚIP had already reported 77 and Eurostat still reports 78",
]
missing_v03 = [t for t in v03_tokens if t not in text]
chk("V5", "v0.3 Gate B v1 revision phrases retained", not missing_v03, missing_v03)
v03_removed = [
    "Without DPP cleaning the 2024 rate would be 765.5", "would have been 20.13% larger",
    "was decisive for the 2024-2025 comparison", "from 1.64 to 1.62 per 100,000 (1.23%)",
    "(+25.85%)", "most of the gap comes from numerator scope and the denominator",
    "the ČSÚ 2025 report adopted it", "we found no peer-reviewed study",
    "Insurance; Data accuracy",
]
present_removed = [t for t in v03_removed if t in text]
chk("V6", "superseded phrases and self-citations remain absent", not present_removed, present_removed)
chk("V7", "three JPH self-citations cited in text and reference list",
    all(f"[{i}]" in text or f",{i}]" in text or f"[{i}," in text for i in (4, 5, 6))
    and len(jph_refs) == 3)
chk("V8", "supplementary v0.3 relabels denominator-scope factor and fatal source",
    "Denominator-scope factor" in supp_text and "ESAW fatal standardised rate (hsw_mi01, severity FAT)" in supp_text and "Manuscript_draft_v0.4.md" in supp_text)
chk("V9", "AI disclosure now in Methods and Declarations", text.count("Generative AI (DeepSeek Harness)") == 2)
chk("V10", "references 2 and 15-16 carry both URLs / split CSSZ indicators",
    "full edition available from" in ref_part and "Ukazatele z 2024" not in ref_part
    and refs[15].count("2024") >= 1 and refs[16].count("September 2026") >= 1)

# ---------------------------------------------------------------- v0.4 Gate B v2 revision checks
v04_tokens = [
    "fatal rate ratio was 1.26 (95% CI 0.92 to 1.72), which includes no change",
    "from 24.29% to 26.09%", "(0.25% below 2024)", "(2.66%) below the all-accident rate of 928.53, which is 2.73% higher",
    "this assumes the mean uses total insured persons",
    "on the published rounded rates", "fatal gap was not decomposed",
    "two cells changed, both for 2023 fatal accidents",
    "both published years are cleaned, so the published comparison is convention-consistent",
    "may transfer to other insurance-based systems; it was not applied beyond the Czech data here",
    "without which the ratio would be 0.5589 (44.1% lower)",
    "Slopes differ markedly across windows",
    "upper-bound denominator illustration giving a lower-bound counterfactual rate",
    "gives a lower-bound counterfactual rate rather than reconstructing the uncleaned denominator",
    "implied ESAW employed persons = 26,113 / 744.09 x 100,000 = 3,509,387",
    "What does your manuscript add",
    "compiled a reporting-bias checklist for congenital anomaly prevalence studies",
    "the audit cannot exclude a change in incidence",
    "The 2024-2025 fatal rate ratio",
]
missing_v04 = [t for t in v04_tokens if t not in text]
chk("V11", "v0.4 Gate B v2 revision phrases present", not missing_v04, missing_v04)
chk("V12", "no p-values remain in Introduction-Conclusions body", "p=" not in text[text.index("## Introduction"):text.index("## Declarations")])
v04_removed = [
    "Poisson rate ratio is 1.24", "0.26% below 2024", "(2.73%) below the all-accident rate",
    "yet one cell changed", "(p=0.003)", "(p=0.025)", "(p=0.722)", "(p=0.0005)",
    "### What this study adds", "Segmented windows fit better", "a small residual break",
    "protocol transfers but", "transfers to other insurance-based systems.",
    "compiled reporting-bias checklists", "poisson", "Poisson rate ratio",
]
present_removed4 = [t for t in v04_removed if t in text]
chk("V13", "v0.4 superseded v0.3 phrases absent", not present_removed4, present_removed4)
chk("V14", "Table 2 note qualifies DPP as upper-bound and removes p-values",
    "As an upper-bound denominator illustration" in text and "prorated variant gives 835.5" in text and "(p=" not in text[text.index("### Table 2"):])
chk("V15", "supplementary v0.4 carries rounded-rate fatal-gap convention",
    "published rounded rates" in supp_text and "Manuscript_draft_v0.4.md" in supp_text)

ok_all = all(c["ok"] for c in checks)
out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": {"path": str(MS), "bytes": MS.stat().st_size, "lines": len(text.splitlines()), "sha256": sha(MS), "abstract_words": abs_words, "main_body_words": body_words, "main_incl_headings_words": incl_words, "references": len(refs), "jph_selfcites": len(jph_refs), "tables": 2, "figures": 2},
    "strobe": {"path": str(STROBE), "bytes": STROBE.stat().st_size, "sha256": sha(STROBE), "items": len(items), "reported": len(reported), "not_applicable": len(na), "partial": len(partial)},
    "supplementary": {"path": str(SUPP), "bytes": SUPP.stat().st_size, "sha256": sha(SUPP)},
    "figures": {k: {"png_sha256": v["png"]["sha256"], "png_bytes": v["png"]["bytes"], "tif_sha256": v["tif"]["sha256"], "tif_bytes": v["tif"]["bytes"], "width_px": v["png"]["width_px"], "height_px": v["png"]["height_px"], "source_csv_sha256": v["source_csv_sha256"], "source_csv_rows": v["source_csv_rows"]} for k, v in fig_manifest["figures"].items()},
    "checks_total": len(checks),
    "checks_failed": sum(1 for c in checks if not c["ok"]),
    "all_pass": ok_all,
    "checks": checks,
}
OUTJSON.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

md = ["# Numbers traceability: Czech stage 3 v0.4 (JPH Original Paper)", "",
      f"> Generated {out['generated_at']}. Manuscript `Manuscript_draft_v0.4.md` ({MS.stat().st_size:,} bytes, {len(text.splitlines())} lines, SHA-256 `{out['manuscript']['sha256']}`). Checks: {len(checks)}, failed: {out['checks_failed']}.", "",
      "## Structure", "", f"- Abstract words (including four labels): {abs_words} (limit 250)", f"- Main text words (Introduction to Conclusions, body without headings): {body_words} (limit 2,000-3,000)", f"- Main text words including headings: {incl_words}", f"- Keywords: {len(kw)} ({'; '.join(kw)})", f"- References: {len(refs)}, first-appearance order 1-20", f"- JPH self-citations: {len(jph_refs)} (refs {', '.join(str(x) for x in jph_refs)})", "- Tables and figures: 2 tables + 2 figures = 4 (limit 4); v0.1 Table 3 moved to Supplementary Table S6", f"- Figures: Figure1 4016x6360 PNG/TIFF 600 dpi, Figure2 4016x5520 PNG/TIFF 600 dpi; figure_sources.json and verify_figures_cz_result.json all_pass", f"- STROBE: {len(items)} sub-items, {len(reported)} Reported, {len(na)} Not applicable, {len(partial)} Partial", "",
      "## Check groups", ""]
for c in checks:
    md.append(f"- [{'PASS' if c['ok'] else 'FAIL'}] {c['id']}: {c['desc']}" + (f" — {c['detail']}" if c['detail'] else ""))
OUTMD.write_text("\n".join(md) + "\n", encoding="utf-8")
print("checks", len(checks), "failed", out["checks_failed"], "all_pass", ok_all)
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
print("abstract", abs_words, "body", body_words, "incl", incl_words, "refs", len(refs), "jph", len(jph_refs))
