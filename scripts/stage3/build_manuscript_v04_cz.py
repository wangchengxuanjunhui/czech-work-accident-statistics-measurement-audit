# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.4.md from v0.3 for the Czech work accident measurement audit.

v0.4 addresses the Gate B v2 re-review findings (all P0 none): fatal rate ratio
1.26 (95% CI 0.92 to 1.72) with unbounded CI, 0.25% not 0.26%, 2.66% below
(2.73% higher) for 904 vs 928.53, published-rounded-rates convention for fatal
gaps, two cells changed, DPP upper-bound denominator/lower-bound rate wording
with cleaned-vs-cleaned note, 0.5589 clause, A6 derivation, p-value removal for
descriptive slopes, heading "What does your manuscript add", narrowed checklist
citation, softened transferability, lower-bound Limitations wording, Table 1/2
notes and abstract trim to 250 words with true-incidence caveat. Reads v0.3 only.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V03 = S3 / "Manuscript_draft_v0.3.md"
V04 = S3 / "Manuscript_draft_v0.4.md"
CAP = S3 / "figures" / "figure_captions.md"

text = V03.read_text(encoding="utf-8")

edits = [
    # abstract: caveat + trims to stay at 250 words
    ("Czech work accident statistics, published annually by the Czech Statistical Office (ČSÚ) with the State Labour Inspection Office (SÚIP), inform safety monitoring and international comparison.",
     "Czech work accident statistics, published by the Czech Statistical Office (ČSÚ) and the State Labour Inspection Office (SÚIP), inform safety monitoring and international comparison."),
    ("Cross-source measurement audit of the 2025 and 2024 annual reports and 13 frozen official files, without individual-level data. We recomputed rates, decomposed the 2024-2025 rate change, quantified the 2024 exclusion of agreement workers (DPP) from the denominator, compared overlap across editions and sources, and factorised the gap between national and European (ESAW) rates.",
     "Cross-source measurement audit of the 2025 and 2024 reports and 13 frozen official files, without individual-level data. We recomputed rates, decomposed the 2024-2025 change, quantified the 2024 exclusion of agreement workers (DPP) from the denominator, compared overlap across editions and sources, and factorised the national-European (ESAW) gap."),
    ("Adding all 958,918 end-2024 DPP registrations as an upper bound gives a 2024 rate of 765.5 and a change of +21.30% (half-year prorated 835.5, +11.14%).",
     "Adding all 958,918 end-2024 DPP registrations as an upper bound gives a 2024 rate of 765.5 and +21.30% change (half-year prorated 835.5, +11.14%)."),
    ("**Conclusions** In the published series the 2025 rise reflects a contracting insured denominator, not more counted accidents. Users should state definition, denominator and report edition.",
     "**Conclusions** In the published series the 2025 rise reflects a contracting insured denominator, not more counted accidents; the audit cannot exclude a change in true incidence. Users should state definition, denominator and edition."),
    # intro checklist citation narrowed
    ("Public health surveillance research has applied statistical anomaly tests to flag unreliable registers [5] and compiled reporting-bias checklists [6].",
     "Public health surveillance research has applied statistical anomaly tests to flag unreliable registers [5] and compiled a reporting-bias checklist for congenital anomaly prevalence studies [6]."),
    # Methods A6 derivation
    ("the national insured persons over the implied ESAW employed persons (26,113 divided by the crude rate 744.09), and the ESAW standardised rate over the crude rate.",
     "the national insured persons over the implied ESAW employed persons (implied ESAW employed persons = 26,113 / 744.09 x 100,000 = 3,509,387), and the ESAW standardised rate over the crude rate."),
    # Results: remove p-values for descriptive slopes; 0.25%; fatal rate ratio; two cells; DPP wording; 904 pct; ESAW convention; fatal gap not decomposed
    ("The decline was concentrated before 2020. The slope of the all-accident rate was -12.18 per year over 2015-2025 (p=0.003), -23.31 per year over 2015-2019 (p=0.025) and -2.55 per year over 2022-2025 (p=0.722).",
     "The decline was concentrated before 2020. The descriptive slope of the all-accident rate was -12.18 per year over 2015-2025, -23.31 per year over 2015-2019 and -2.55 per year over 2022-2025."),
    ("With the 2024 insured count the 2025 rate would have been 917.2 per 100,000 (0.26% below 2024), whereas with 2024 accidents and the 2025 denominator it would have been 930.9.",
     "With the 2024 insured count the 2025 rate would have been 917.2 per 100,000 (0.25% below 2024), whereas with 2024 accidents and the 2025 denominator it would have been 930.9."),
    ("Adding the end-2024 stock of 958,918 registrations to the 2024 average insured denominator of 4,764.8 thousand, assuming all were sickness-insured, is an upper-bound illustration: the denominator becomes",
     "Adding the end-2024 stock of 958,918 registrations to the 2024 average insured denominator of 4,764.8 thousand, assuming all were sickness-insured, is an upper-bound denominator illustration giving a lower-bound counterfactual rate: the denominator becomes"),
    ("If the 2024 fatal count were revised down by one to 69, the 2025 increase would be 26.09% instead of 24.29%, illustrating small-count sensitivity rather than a predicted revision; the Poisson rate ratio is 1.24 (95% CI 0.91 to 1.70).",
     "The 2024-2025 fatal rate ratio was 1.26 (95% CI 0.92 to 1.72), which includes no change; a one-case downward revision of the 2024 fatal count to 69 would move the 2025 increase from 24.29% to 26.09%, illustrating small-count sensitivity rather than a predicted revision."),
    ("The report summary cites an average industry rate of 904 per 100,000 (figure 4.16). Recomputing from 42,541 more-than-3-day accidents gives 903.82, so 904 is a more-than-3-day rate, 24.71 per 100,000 (2.73%) below the all-accident rate of 928.53.",
     "The report summary cites an average industry rate of 904 per 100,000 (figure 4.16). Recomputing from 42,541 more-than-3-day accidents gives 903.82, so 904 is a more-than-3-day rate, 24.71 per 100,000 (2.66%) below the all-accident rate of 928.53, which is 2.73% higher; this assumes the mean uses total insured persons."),
    ("The fatal comparison ran opposite: the ESAW standardised fatal rate (hsw_mi01) was 2.04 in 2023 and 2.14 in 2024 against national rates of 1.62 and 1.47, 25.93% and 45.58% higher (Table S6, Figure 2).",
     "The fatal comparison ran opposite: the ESAW standardised fatal rate (hsw_mi01) was 2.04 in 2023 and 2.14 in 2024 against national rates of 1.62 and 1.47, 25.93% and 45.58% higher on the published rounded rates (Table S6, Figure 2); the fatal gap was not decomposed because the frozen datasets contain no corresponding fatal employed-person denominator."),
    ("Excluding 2020-2021 with calendar-year spacing retained, the full-period slope was -12.19 per year (p=0.0005) against -12.18 (p=0.003).",
     "Excluding 2020-2021 with calendar-year spacing retained, the full-period slope was -12.19 per year against -12.18."),
    # Discussion main findings: two cells; DPP cleaned-vs-cleaned
    ("Second, the 2024 DPP cleaning could materially change the 2024-2025 comparison. Adding all 958,918 end-2024 DPP registrations to the 2024 average denominator as an upper bound raises the denominator by 20.13%, lowers the 2024 rate to 765.5 and gives a change of +21.30% (half-year prorated +11.14%).",
     "Second, both published years are cleaned, so the published comparison is convention-consistent; the 2024 DPP cleaning nevertheless bounds comparisons with earlier years: adding all 958,918 end-2024 DPP registrations to the 2024 average denominator as an upper bound raises the denominator by 20.13%, lowers the 2024 rate to 765.5 and gives a change of +21.30% (half-year prorated +11.14%)."),
    ("Third, the two editions and five sources agree almost perfectly, yet one cell changed: 2023 fatal accidents moved from 78 to 77, SÚIP had already reported 77 and Eurostat still reports 78.",
     "Third, the two editions and five sources agree almost perfectly, yet two cells changed, both for 2023 fatal accidents (total 78 to 77, male 74 to 73; SÚIP had already reported 77 and Eurostat still reports 78)."),
    # What is already known checklist citation narrowed
    ("Public health surveillance researchers have used distribution and anomaly tests to flag unreliable registers [5] and compiled reporting-bias checklists [6].",
     "Public health surveillance researchers have used distribution and anomaly tests to flag unreliable registers [5] and compiled a reporting-bias checklist for congenital anomaly prevalence studies [6]."),
    # heading per JPH wording
    ("### What this study adds", "### What does your manuscript add"),
    # Implications: add 0.5589 clause; soften fit; softened transfer; checklist logic
    ("Segmented windows fit better than one full-period slope: the decline is concentrated in 2015-2019 and the series is flat from 2022 to 2025.",
     "Slopes differ markedly across windows: the decline is concentrated in 2015-2019 and the series is flat from 2022 to 2025."),
    ("partly offset by the larger national insured denominator relative to the implied ESAW employed denominator (1.3583), while the fatal comparison runs opposite.",
     "partly offset by the larger national insured denominator relative to the implied ESAW employed denominator (1.3583), without which the ratio would be 0.5589 (44.1% lower), while the fatal comparison runs opposite."),
    ("The audit protocol (cross-edition reconciliation, denominator decomposition, insurance-rule tracing) transfers to other insurance-based systems.",
     "The audit protocol (cross-edition reconciliation, denominator decomposition, insurance-rule tracing) may transfer to other insurance-based systems; it was not applied beyond the Czech data here."),
    ("following reporting-bias checklists [6].", "following the logic of reporting checklists [6]."),
    # Limitations: remove small, lower-bound wording, softened protocol
    ("so a small residual break around 2023-2024 cannot be ruled out; the DPP illustration adds an end-2024 stock to an annual average, assumes all registrations were insured and linear accrual from July 2024 when prorated, and therefore bounds rather than reconstructs the uncleaned denominator.",
     "so a residual break around 2023-2024 cannot be ruled out; the DPP illustration adds an end-2024 stock to an annual average, assumes all registrations were insured and linear accrual from July 2024 when prorated, and therefore gives a lower-bound counterfactual rate rather than reconstructing the uncleaned denominator."),
    ("Findings describe the Czech system; the protocol transfers but the numerical reading rules do not.",
     "Findings describe the Czech system; the protocol may transfer but the numerical reading rules do not."),
    # Table 1 note
    ("which is 24.71 per 100,000 (2.73%) below the 2025 all-accident rate.",
     "which is 24.71 per 100,000 (2.66%) below the 2025 all-accident rate, the latter being 2.73% higher."),
    # Table 2 note
    ("Note: The 2024 rate without DPP cleaning would have been 765.5 and the 2024-2025 change +21.30% rather than +0.98%. Trend slopes of the all-accident rate per 100,000 were -12.18 per year over 2015-2025 (p=0.003), -23.31 over 2015-2019 (p=0.025) and -2.55 over 2022-2025 (p=0.722). A one-case downward revision of the 2024 fatal count (70 to 69) would change the 2025 fatal increase from +24.29% to +26.09%.",
     "Note: As an upper-bound denominator illustration (all 958,918 end-2024 DPP registrations assumed sickness-insured and added to the 2024 average denominator), the 2024 rate would be 765.5 and the 2024-2025 change +21.30% rather than +0.98%; the prorated variant gives 835.5 and +11.14%. Descriptive trend slopes of the all-accident rate per 100,000 were -12.18 per year over 2015-2025, -23.31 over 2015-2019 and -2.55 over 2022-2025. A one-case downward revision of the 2024 fatal count (70 to 69) would change the 2025 fatal increase from +24.29% to +26.09%."),
]
for old, new in edits:
    n = text.count(old)
    assert n == 1, (old[:80], n)
    text = text.replace(old, new)

# ---- final trims to keep the inclusive word count under 3,000
trims = [
    ("These describe rules or selected rates. ", ""),
    ("reporting and recognition rules, insurance coverage", "reporting rules, insurance coverage"),
    ("The 2025 report applies the Labour Code work accident definition", "The 2025 report applies the Labour Code definition"),
    ("We conducted a cross-source measurement audit of publicly available aggregate official statistics. The unit of analysis was the published table cell or annual series. No individual-level records were used. Reporting follows the STROBE statement, adapted to aggregate tables where the items concern cells and periods rather than participants [11].",
     "We conducted a cross-source measurement audit of publicly available aggregate official statistics. The unit of analysis was the published table cell or annual series; no individual-level records were used. Reporting follows STROBE, adapted to aggregate tables where items concern cells and periods rather than participants [11]."),
    ("According to table 16 of the ČSSZ 2024 activity report, registered employees rose from 4,670,825 at the end of 2023 to 5,629,743 at the end of 2024 (+958,918, +20.5%). Average insured employees changed little, from 4,667.9 to 4,669.4 thousand.",
     "ČSSZ table 16 reports registered employees rising from 4,670,825 at the end of 2023 to 5,629,743 at the end of 2024 (+958,918, +20.5%), while average insured employees changed little, from 4,667.9 to 4,669.4 thousand."),
    ("and 13 frozen official files, without individual-level data. We recomputed", "and 13 frozen files, without individual-level data. We recomputed"),
    ("the audit cannot exclude a change in true incidence.", "the audit cannot exclude a change in incidence."),
    ("and all external controls matched the national table within the differences reported above.", "and external controls matched the national table as reported above."),
    ("Czech work accident literature has described the legal framework", "Czech studies have described the legal framework"),
    ("The report summary cites an average industry rate", "The report cites an average industry rate"),
]
for old, new in trims:
    n = text.count(old)
    assert n == 1, (old[:80], n)
    text = text.replace(old, new)

# ---- figure legends: update from figure_captions.md (already updated for v0.4)
cap_text = CAP.read_text(encoding="utf-8")
cap_body = cap_text.split("# Figure captions", 1)[1].strip()
cap_paras = [p.strip() for p in cap_body.split("\n\n") if p.strip()]
assert len(cap_paras) == 2
embed1 = "![Figure 1](figures/Figure1_Czech_rates_denominator_decomposition.png)"
embed2 = "![Figure 2](figures/Figure2_Czech_ESAW_gap_factors.png)"
legends_block = f"{cap_paras[0]}\n\n{embed1}\n\n{cap_paras[1]}\n\n{embed2}\n"
i1 = text.index("### Figure legends")
text = text[:i1] + "### Figure legends\n\n" + legends_block

V04.write_text(text, encoding="utf-8", newline="\n")
lines = text.splitlines()
print("wrote", V04)
print("bytes", V04.stat().st_size, "lines", len(lines), "sha256", hashlib.sha256(V04.read_bytes()).hexdigest())
mi = text.index("## Introduction")
mdecl = text.index("## Declarations")
main_body = "\n".join(l for l in text[mi:mdecl].splitlines() if not l.startswith("#"))
body_words = len(re.findall(r"\S+", main_body))
incl_words = len(re.findall(r"\S+", text[mi:mdecl]))
m = re.search(r"## Abstract\n(.*?)\n## Introduction", text, re.S)
abs_txt = m.group(1).split("**Keywords:**")[0]
abs_words = len(re.findall(r"\S+", abs_txt))
print("abstract_words", abs_words, "body_words", body_words, "incl_headings_words", incl_words)
print("tables", len(re.findall(r"^### Table \d+\.", text, re.M)), "refs", len(re.findall(r"^\d+\. ", text[text.index("## References"):text.index("## Tables")], re.M)))
print("p_values_in_body", len(re.findall(r"p=", text[mi:mdecl])))
