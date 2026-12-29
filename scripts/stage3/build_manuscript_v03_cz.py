# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.3.md from v0.2 for the Czech work accident measurement audit.

v0.3 addresses Gate B v1 P1/P2 items: DPP upper-bound reframing + prorated variant,
-1.28% revision correction, +25.82% fatal-rate change, sex split of the 2023 fatal
revision, denominator-scope factor labelling and Implications direction, 13-file
enumeration and ESAW fatal source (hsw_mi01), JPH self-citations reduced from 7 to 3,
causal qualification, transferability, limited-search phrasing, AI disclosure in
Methods, SÚIP 2025 count 36,076, Poisson CI, one-case sensitivity context, keywords,
split ČSSZ indicator references, both 2024 report URLs, figure captions from
figure_captions.md. Reads v0.2 only; writes v0.3 only.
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
V02 = S3 / "Manuscript_draft_v0.2.md"
V03 = S3 / "Manuscript_draft_v0.3.md"
CAP = S3 / "figures" / "figure_captions.md"

text = V02.read_text(encoding="utf-8")

edits = [
    # E1 abstract ESAW factor wording
    ("the product of numerator (0.6144), denominator (1.3583) and standardisation (0.9096) factors, while ESAW fatal rates were 25.93% higher.",
     "the product of numerator (0.6144), denominator-scope (1.3583) and standardisation (0.9096) factors, while ESAW fatal rates were 25.93% higher."),
    # E2 abstract DPP upper bound + prorated
    ("Without DPP cleaning the 2024 rate would be 765.5 and the change +21.30%.",
     "Adding all 958,918 end-2024 DPP registrations to the 2024 average denominator as an upper bound gives a 2024 rate of 765.5 and a change of +21.30% (half-year prorated 835.5, +11.14%)."),
    # E3 abstract conclusions qualified
    ("The 2025 rise reflects a contracting insurer denominator, not more accidents.",
     "In the published series the 2025 rise reflects a contracting insured denominator, not more counted accidents."),
    # E4 intro P2: drop 4 removed JPH self-citations
    ("Studies of occupational injury severity across workplaces rely on national registry data [4], and prevention evaluations depend on the same counts [5]. Public health surveillance research has applied statistical anomaly and distribution tests to flag unreliable registers [6,7], documented discrepancies in routine health data [8] and compiled reporting-bias checklists [9]. Occupational safety interventions in smaller enterprises likewise depend on knowing where injuries are concentrated [10].",
     "Studies of occupational injury severity across workplaces rely on national registry data [4], and prevention evaluations depend on the same counts. Public health surveillance research has applied statistical anomaly tests to flag unreliable registers [6] and compiled reporting-bias checklists [9]."),
    # E5 limited search
    ("Within OpenAlex, Crossref and PubMed searches on 29 December 2026, we found no peer-reviewed study",
     "Within a search limited to OpenAlex, Crossref and PubMed on 29 December 2026, we identified no peer-reviewed study"),
    # E6 data sources: 13-file enumeration and ESAW fatal source
    ("the 2024 annual report in excerpt and full editions [2], the SÚIP analytical reports on work accident occurrence for 2025 [16] and 2024 [17], the 2024 ČSSZ activity report [18] and the ČSSZ selected statistical indicators for 2024 and September 2026 [19], the 2024 analysis of the development of sickness insurance from the Ministry of Labour and Social Affairs [20], and the Eurostat ESAW datasets hsw_n2_01 [21], hsw_n2_02 [22] and hsw_mi01 [23] for 2013-2024.",
     "the 2024 annual report (excerpt in Word and PDF, full Word edition) [2], the SÚIP analytical reports on work accident occurrence for 2025 [16] and 2024 [17], the 2024 ČSSZ activity report [18] and the ČSSZ selected statistical indicators for 2024 {C19A} and September 2026 {C19B}, the 2024 analysis of the development of sickness insurance from the Ministry of Labour and Social Affairs [20], and the Eurostat ESAW datasets hsw_n2_01 [21], hsw_n2_02 [22] and hsw_mi01 [23] for 2013-2024; hsw_mi01 supplies both non-fatal and fatal standardised incidence rates by NACE activity and severity."),
    # T1 definitions compression
    ("The 2025 report applies the work accident definition of the Labour Code (Act No. 262/2006 Coll., section 271k). A fatal accident is a death within one year, a severe accident requires hospitalisation of more than five days, and an absence of more than three days excludes the accident day. The all-accident series also includes absences of three days or less. Insured persons are the average number of sickness-insured persons (employees and the self-employed). From 2024 the report excludes all DPP workers from the insured denominator. The ESAW non-fatal indicator covers NACE sections A and C-N, uses employed persons as the denominator and is standardised to the EU sector structure [23].",
     "The 2025 report applies the Labour Code work accident definition (Act No. 262/2006 Coll., section 271k). A fatal accident is a death within one year, a severe accident requires hospitalisation over five days, and an absence over three days excludes the accident day; the all-accident series also includes absences of three days or less. Insured persons are average sickness-insured persons (employees and the self-employed); from 2024 the report excludes all DPP workers from this denominator. The ESAW non-fatal indicator covers NACE sections A and C-N, uses employed persons as the denominator and is standardised to the EU sector structure [23]."),
    # E7 A3 upper-bound + prorated
    ("A3 added the 958,918 DPP registrations at the end of 2024 reported by ČSSZ to the 2024 insured denominator and recomputed the 2024 rate and the change.",
     "A3 added the 958,918 DPP registrations recorded at the end of 2024 by ČSSZ to the 2024 average insured denominator, assuming all were sickness-insured, as an upper-bound illustration; it recomputed the 2024 rate and the change and repeated the calculation with half-year proration."),
    # E8 A6 implied employed derivation
    ("the national insured persons over the implied ESAW employed persons, and the ESAW standardised rate over the ESAW crude rate.",
     "the national insured persons over the implied ESAW employed persons (the ESAW A+C-N count 26,113 divided by the crude rate 744.09), and the ESAW standardised rate over the ESAW crude rate."),
    # E9 A8 descriptive slopes, calendar spacing
    ("A8 ran sensitivity checks on trend windows (ordinary least squares slopes), definition,",
     "A8 ran sensitivity checks on trend windows (ordinary least squares slopes, descriptive only, with calendar-year spacing retained), definition,"),
    # E10 AI disclosure in Methods
    ("Calculations used Python 3.14 and an independent script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure). No value was imputed.",
     "Calculations used Python 3.14 and an independent script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure). No value was imputed. Generative AI (DeepSeek Harness) was used for language editing and code drafting; all outputs were verified against the frozen source files."),
    # E11 fatal rate exact pct
    ("and the fatal rate from 1.47 to 1.85 per 100,000 (+25.85%).",
     "and the fatal rate from 1.47 to 1.85 per 100,000 (+25.82%)."),
    # E12 DPP paragraph
    ("The 2025 report states that from 2024 DPP workers are excluded, and footnote 3 of the full 2024 report explains that the 2024 insured data were cleaned of all DPP persons because the registration obligation introduced in July 2024 added DPP workers regardless of whether their pay qualified them for sickness insurance. According to table 16 of the ČSSZ 2024 activity report, registered employees rose from 4,670,825 at the end of 2023 to 5,629,743 at the end of 2024, an increase of 958,918 (+20.5%). Average insured employees, in contrast, changed from 4,667.9 thousand in 2023 to 4,669.4 thousand in 2024. If the 958,918 DPP registrations are added back to the 2024 insured denominator of 4,764.8 thousand, the denominator becomes 5,723.7 thousand (+20.13%), the 2024 rate 765.5 instead of 919.56, and the 2024-2025 rate change +21.30% instead of +0.98% (Figure 1D). At 30 September 2025 ČSSZ reported 5,025,381 registered employees, of whom 4,438,074 were insured employees and 587,307 (11.69%) were DPP workers without sickness insurance.",
     "The 2025 report states that from 2024 DPP workers are excluded, and footnote 3 of the full 2024 report explains that the 2024 insured data were cleaned of all DPP persons because the registration obligation introduced in July 2024 added DPP workers regardless of whether their pay qualified them for sickness insurance. According to table 16 of the ČSSZ 2024 activity report, registered employees rose from 4,670,825 at the end of 2023 to 5,629,743 at the end of 2024, an increase of 958,918 (+20.5%). Average insured employees changed from 4,667.9 thousand in 2023 to 4,669.4 thousand in 2024. Adding the end-2024 stock of 958,918 registrations to the 2024 average insured denominator of 4,764.8 thousand, assuming all were sickness-insured, is an upper-bound arithmetic illustration: the denominator becomes 5,723.7 thousand (+20.13%), the 2024 rate 765.5 and the 2024-2025 change +21.30% against a cleaned 2025 (Figure 1D). Prorated over the half-year after July 2024 the denominator would be 5,244.3 thousand, the 2024 rate 835.5 and the change +11.14%. At 30 September 2025 ČSSZ reported 5,025,381 registered employees, of whom 4,438,074 were insured employees and 587,307 (11.69%) were DPP workers without sickness insurance."),
    # E13 revisions paragraph
    ("The 2023 value of 77 had already appeared in the SÚIP 2024 and 2025 reports (74 and 3), and the ČSÚ 2025 report adopted it. The ČSÚ 2024 report and the Eurostat 2023 value still give 78. The revision moved the 2023 fatal rate from 1.64 to 1.62 per 100,000 (1.23%). Fatal accidents in 2024 (70) agreed across all five sources: ČSÚ 2024, ČSÚ 2025, SÚIP 2024, SÚIP 2025 and Eurostat. If the 2024 fatal count were revised down by one to 69, the 2025 increase would be 26.09% instead of 24.29%.",
     "The 2023 value of 77 had already appeared in the SÚIP 2024 and 2025 reports (74 men and 3 women), and the ČSÚ 2025 report gives 77 with a different sex split (73 men and 4 women). The ČSÚ 2024 report and the Eurostat 2023 release still give 78. The revision moved the 2023 fatal rate from 1.64 to 1.62 per 100,000 (exact counts 1.6363 to 1.6153, -1.28%). Fatal accidents in 2024 (70) agreed across all five sources: ČSÚ 2024, ČSÚ 2025, SÚIP 2024, SÚIP 2025 and Eurostat. If the 2024 fatal count were revised down by one to 69, the 2025 increase would be 26.09% instead of 24.29%, illustrating mechanical small-count sensitivity rather than a predicted revision; the Poisson rate ratio for the 2024-2025 fatal increase is 1.24 (95% CI 0.91 to 1.70)."),
    # T2 sector/size compression + E14 denominator wording
    ("Rates were highest in agriculture (2,378 per 100,000), water supply and waste (2,171), mining (1,745), transport (1,450) and manufacturing (1,304), and lowest in finance (71), information and communication (95) and professional activities (161), a 33.5-fold range. The six size classes also summed exactly to 42,541: 500 or more employees 12,761 (30.00%), 1-49 employees 11,167 (26.25%), 100-249 employees 7,733 (18.18%), 50-99 employees 6,094 (14.33%), 250-499 employees 4,526 (10.64%) and the self-employed 260 (0.61%).",
     "Rates per 100,000 insured persons in each section were highest in agriculture (2,378), water supply and waste (2,171), mining (1,745), transport (1,450) and manufacturing (1,304), and lowest in finance (71), information and communication (95) and professional activities (161), a 33.5-fold range. The six size classes summed exactly to 42,541: 500 or more 12,761 (30.00%), 1-49 11,167 (26.25%), 100-249 7,733 (18.18%), 50-99 6,094 (14.33%), 250-499 4,526 (10.64%) and self-employed 260 (0.61%)."),
    # E15 ESAW factor sentence
    ("The ratio factorised exactly: numerator factor 0.6144 (ESAW A+C-N count 26,113 against 42,500 national more-than-3-day accidents), denominator factor 1.3583 (4,766,900 insured persons against 3,509,387 implied ESAW employed persons in A+C-N) and standardisation factor 0.9096 (676.8 against the ESAW crude rate of 744.09), giving the product 0.7591.",
     "The ratio factorised exactly: numerator factor 0.6144 (ESAW A+C-N count 26,113 against 42,500 national more-than-3-day accidents), denominator-scope factor 1.3583 (4,766,900 national insured persons across all sectors against 3,509,387 implied ESAW employed persons in A+C-N, combining sector coverage with the insured-versus-employed difference) and standardisation factor 0.9096 (676.8 against the ESAW crude rate of 744.09), giving the product 0.7591."),
    # E16 SÚIP count and residual gap
    ("The ESAW total matched the SÚIP report within one case in 2023 (35,762 against 35,763) and exactly in 2024 (35,874), while SÚIP 2024 was 16.10% below the national more-than-3-day count (42,756) and SÚIP 2025 15.20% below 42,541.",
     "The ESAW total matched the SÚIP report within one case in 2023 (35,762 against 35,763) and exactly in 2024 (35,874), while SÚIP 2024 (35,874) was 16.10% below the national more-than-3-day count (42,756) and SÚIP 2025 (36,076) 15.20% below 42,541; the sources do not explain this residual gap between inspection-reported and sickness-insurance-counted accidents."),
    # E17 ESAW fatal source in Results
    ("the ESAW standardised fatal rate was 2.04 per 100,000 in 2023 and 2.14 in 2024",
     "the ESAW standardised fatal rate (hsw_mi01) was 2.04 per 100,000 in 2023 and 2.14 in 2024"),
    # E18 calendar spacing in sensitivity
    ("Excluding 2020-2021, the full-period slope was -12.19 per year (p=0.0005) against -12.18 (p=0.003).",
     "Excluding 2020-2021 with calendar-year spacing retained, the full-period slope was -12.19 per year (p=0.0005) against -12.18 (p=0.003)."),
    # T3 what is already known
    ("Studies based on national registries show that workplace and age pattern injury severity [4], and prevention interventions depend on the same counts [5]. Public health surveillance researchers have used distribution and anomaly tests to flag unreliable registers [6,7], documented discrepancies in routine health data [8] and compiled reporting-bias checklists [9].",
     "Studies based on national registries show that workplace and age pattern injury severity [4], and prevention interventions depend on the same counts. Public health surveillance researchers have used distribution and anomaly tests to flag unreliable registers [6] and compiled reporting-bias checklists [9]."),
    # E19 main findings DPP sentence
    ("Second, the 2024 exclusion of DPP workers was decisive for the 2024-2025 comparison. If the 2024 insured data had not been cleaned, the denominator would have been 20.13% larger, the 2024 rate 765.5 and the change +21.30%.",
     "Second, the 2024 DPP cleaning could materially change the 2024-2025 comparison. Adding all 958,918 end-2024 DPP registrations to the 2024 average denominator as an upper bound raises the denominator by 20.13%, lowers the 2024 rate to 765.5 and gives a change of +21.30% (half-year prorated +11.14%)."),
    # T4 what this study adds
    ("This audit contributes three things. It attributes the 2024-2025 rate rise to the denominator and quantifies the DPP cleaning, showing how large the misreading would be without it. It documents a transparent revision timeline for 2023 fatal accidents across five sources and the consequences of a one-case change for annual percentages. It gives an exact multiplier decomposition of the gap between the national and ESAW rates, including the opposite direction of the fatal comparison, and separates the 904 figure from the all-accident rate of 928.53. Together these findings turn a set of widely quoted annual figures into a small set of explicit reading rules.",
     "This audit contributes three things. It attributes the 2024-2025 rate rise to the denominator and bounds the DPP cleaning effect. It documents a revision timeline for 2023 fatal accidents across five sources and the consequence of a one-case change. It gives an exact multiplier decomposition (numerator scope, denominator scope, standardisation) of the national-ESAW gap, including the opposite fatal direction, and separates the 904 figure from 928.53. Together these findings turn widely quoted annual figures into explicit reading rules."),
    # T5 implications para 1 opening trim + E21 direction fix + transferability
    ("Analysts who use the Czech series as an outcome should state the definition (all accidents or more-than-3-day), the denominator (total insured persons or employees only) and the report edition (2024 or 2025), and should report the numerator and denominator alongside any rate. Segmented windows describe the data better than a single full-period slope: the decline is concentrated in 2015-2019 and the series is flat from 2022 to 2025. For international comparison, ESAW standardised rates should not be substituted for national rates; most of the gap comes from numerator scope and the denominator, with standardisation a smaller third factor, and the fatal comparison moves in the opposite direction.",
     "Analysts using the Czech series should state the definition (all accidents or more-than-3-day), the denominator (total insured or employees only) and the report edition (2024 or 2025), and report numerator and denominator alongside any rate. Segmented windows fit better than one full-period slope: the decline is concentrated in 2015-2019 and the series is flat from 2022 to 2025. For international comparison, ESAW standardised rates should not be substituted for national rates: the gap is created by narrower ESAW numerator scope (factor 0.6144), slightly widened by standardisation (0.9096) and partly offset by the larger national insured denominator relative to the implied ESAW employed denominator (1.3583), while the fatal comparison moves in the opposite direction. The same audit protocol (cross-edition reconciliation, denominator decomposition and insurance-rule tracing) can be applied to other systems with insurance-based denominators."),
    # E22 implications para 2
    ("For prevention, manufacturing, transport, construction and health and social work account for the largest counts, while agriculture, water supply and mining have the highest rates. The 1-49 employee class accounts for 26.25% of more-than-3-day accidents and the largest establishments for 30.00%, so interventions for smaller enterprises [10] remain relevant alongside programmes for large employers. Injury severity also differs across workplace settings [4], and prevention depends on reliable counts [5]. For surveillance agencies, the audit supports publishing revision logs, reporting both rate definitions, keeping the short-absence series visible and documenting the effect of insurance rule changes, following the logic of reporting checklists and data-quality checks in other public health domains [8,9].",
     "In the 2025 cross-section only, manufacturing, wholesale and retail trade, transport, construction and health and social work account for the largest counts, while agriculture, water supply and mining have the highest rates per 100,000 insured persons in each section. The 1-49 employee class accounts for 26.25% of more-than-3-day accidents and the largest establishments for 30.00%, so interventions for smaller enterprises remain relevant alongside programmes for large employers; these are descriptive distributions, not trends. Injury severity differs across workplace settings [4], and prevention depends on reliable counts. For surveillance agencies, the audit supports publishing revision logs, reporting both rate definitions, keeping the short-absence series visible and documenting the effect of insurance rule changes, following the logic of reporting-bias checklists [9]."),
    # E23 limitations
    ("The audit used published aggregate tables only. It did not use individual or firm records, did not estimate true incidence and makes no causal attribution to policy. Official values for DPP workers with sickness insurance between 2015 and 2023 are not published, so a small residual break around 2023-2024 cannot be ruled out. The reason for the 2023 fatal revision is not documented in the sources, and the sector and size tables are available only for 2025. ESAW data for 2025 have not yet been published. Death is a small-count outcome (70 to 87 per year), so one-case changes alter annual percentages materially. The literature search covered OpenAlex, Crossref and PubMed but not Scopus, Web of Science, Embase or Czech-language databases, and the closest papers were not read in full text. The findings describe the Czech reporting system and do not generalise to countries with different insurance arrangements.",
     "The audit used published aggregate tables only. It did not use individual or firm records, did not estimate true incidence and makes no causal attribution to policy. Official values for DPP workers with sickness insurance between 2015 and 2023 are not published, so a small residual break around 2023-2024 cannot be ruled out; the DPP illustration adds an end-2024 stock to an annual average, assumes all registrations were insured and assumes linear accrual from July 2024 when prorated, so it bounds rather than reconstructs the uncleaned denominator. The reason for the 2023 fatal revision is not documented in the sources, and the sector and size tables are available only for 2025. ESAW data for 2025 have not yet been published. Death is a small-count outcome (70 to 87 per year), so one-case changes alter annual percentages materially. The literature search covered OpenAlex, Crossref and PubMed but not Scopus, Web of Science, Embase or Czech-language databases, and the closest papers were not read in full text, so prior Czech-language audits may have been missed. The findings describe the Czech reporting system; the audit protocol transfers to other insurance-based systems but the numerical reading rules do not."),
    # E24 conclusions
    ("Czech work accident statistics are usable for monitoring occupational safety over the medium term, but the 2015-2025 series carries four measurement features that change how single-year changes should be read: a shrinking insurer denominator, the 2024 cleaning of DPP workers, a 2023 fatal revision and two rate definitions that differ from the ESAW standardised measure. The reported 2024-2025 rise in the all-accident rate (+0.98%) reflects fewer insured persons, not more accidents. Users should report definition, denominator and edition alongside the rate, and surveillance agencies should publish revision logs and both numerator and denominator.",
     "Czech work accident statistics are usable for monitoring occupational safety over the medium term, but the 2015-2025 series carries four measurement features that change how single-year changes should be read: a shrinking insured denominator, the 2024 cleaning of DPP workers, a 2023 fatal revision and two rate definitions that differ from the ESAW standardised measure. In the published rate, the reported 2024-2025 rise in the all-accident rate (+0.98%) is arithmetically attributable to fewer insured persons rather than more counted accidents; the audit cannot exclude a simultaneous change in true incidence. Users should report definition, denominator and edition alongside the rate, and surveillance agencies should publish revision logs and both numerator and denominator."),
    # E25 keywords
    ("**Keywords:** Occupational injuries; Population surveillance; Insurance; Data accuracy; Czech Republic",
     "**Keywords:** Occupational injuries; Population surveillance; Insurance data; Data accuracy; Czech Republic"),
    # T7 intro P1
    ("Work accident statistics are used to set prevention priorities, target inspections and monitor whether occupational safety changes over time. In the Czech Republic, the Czech Statistical Office (ČSÚ) and the State Labour Inspection Office (SÚIP) publish an annual report that combines four national series of work accidents, the number of sickness-insured persons and a set of international indicators [1,2]. These tables are widely cited in national reporting and contribute to the European Statistics on Accidents at Work (ESAW) used for cross-country comparison [3].",
     "Work accident statistics are used to set prevention priorities, target inspections and monitor occupational safety over time. In the Czech Republic, the Czech Statistical Office (ČSÚ) and the State Labour Inspection Office (SÚIP) publish an annual report combining four national work accident series, sickness-insured persons and international indicators [1,2]. These tables inform national reporting and the European Statistics on Accidents at Work (ESAW) used for cross-country comparison [3]."),
    # T8 intro P3
    ("Czech studies of work accidents have described the legal framework and statistical fragments [11], compared the Czech legal framework with Portugal [12], examined causes and circumstances of accidents in the Czech Republic, Slovakia and the European Union [13], and analysed how sickness-insurance rule changes affected incapacity for work in selected Czech regions [14]. These studies describe rules or selected rates. Within a search limited to OpenAlex, Crossref and PubMed on 29 December 2026, we identified no peer-reviewed study that audited the Czech annual series across editions, insurance denominators and the national-European indicator gap.",
     "Czech studies have described the legal framework and statistical fragments [11], compared the Czech framework with Portugal [12], examined accident circumstances in the Czech Republic, Slovakia and the European Union [13], and analysed sickness-insurance effects on incapacity for work [14]. These studies describe rules or selected rates. Within a search limited to OpenAlex, Crossref and PubMed on 29 December 2026, we identified no peer-reviewed study auditing the Czech annual series across editions, insurance denominators and the national-European indicator gap."),
]
for old, new in edits:
    n = text.count(old)
    assert n == 1, (old[:80], n)
    text = text.replace(old, new)

# ---- word-count compressions: replace whole paragraph lines by unique prefix
para_edits = [
    ("Work accident statistics are used to set prevention priorities",
     "Work accident statistics guide prevention priorities, inspection targeting and safety monitoring. In the Czech Republic, the Czech Statistical Office (ČSÚ) and the State Labour Inspection Office (SÚIP) publish an annual report combining four national work accident series, sickness-insured persons and international indicators [1,2]. These tables inform national reporting and the European Statistics on Accidents at Work (ESAW) used for cross-country comparison [3]."),
    ("Czech studies have described the legal framework",
     "Czech studies have described the legal framework and statistical fragments [11], compared the Czech framework with Portugal [12], examined accident circumstances in three countries [13], and analysed sickness-insurance effects on incapacity for work [14]. These describe rules or selected rates. Within a search limited to OpenAlex, Crossref and PubMed on 29 December 2026, we identified no peer-reviewed study auditing the Czech annual series across editions, insurance denominators and the national-European indicator gap."),
    ("We asked four questions.",
     "We asked four questions: how counts, insured persons and rates moved between 2015 and 2025, and whether the 2024-2025 change is a numerator or denominator phenomenon; what the 2024 exclusion of workers on agreements to complete a job (dohoda o provedení práce, DPP) did to the insured denominator and the comparison; whether editions and sources agree, and where they differ; and how much of the national-ESAW difference arises from definition, denominator and standardisation. The aim is a practical reading rule for analysts and practitioners; we do not estimate incidence, test causal effects or generalise beyond the published aggregates."),
    ("On 29 December 2026 we retrieved and froze 13 official files",
     "On 29 December 2026 we froze 13 official files: the 2025 ČSÚ and SÚIP annual report (code 260004-25, 91 pages) [1], the 2024 annual report (excerpt in Word and PDF, full Word edition) [2], SÚIP analytical reports for 2025 [16] and 2024 [17], the 2024 ČSSZ activity report [18], ČSSZ statistical indicators for 2024 {C19A} and September 2026 {C19B}, the 2024 MPSV sickness-insurance analysis [20], and Eurostat ESAW datasets hsw_n2_01 [21], hsw_n2_02 [22] and hsw_mi01 [23] for 2013-2024; hsw_mi01 supplies non-fatal and fatal standardised incidence rates by NACE activity and severity. Each file was recorded with its byte size and SHA-256 hash (Supplementary Table S5)."),
    ("A1 recomputed each published rate",
     "A1 recomputed each published rate as accidents divided by insured persons times 100,000 and checked adjacent-year changes. A2 wrote the 2024-2025 rate ratio as the accident ratio divided by the insured-person ratio, with numerator effect ln(accident ratio), denominator effect minus ln(insured ratio) and net effect ln(rate ratio), and computed two counterfactual rates (2025 accidents with 2024 insured persons, 2024 accidents with the 2025 insured count). A3 added the 958,918 end-2024 DPP registrations reported by ČSSZ to the 2024 average insured denominator, assuming all were sickness-insured, as an upper-bound illustration; it recomputed the 2024 rate and change and repeated the calculation with half-year proration. A4 compared the 10 overlapping years 2015-2024 across 12 cells per year (120 cells) between the two reports. A5 compared fatal counts for 2023-2025 across the four ČSÚ and SÚIP reports and Eurostat. A6 decomposed the ratio of the ESAW standardised non-fatal rate to the national more-than-3-day rate into: the ESAW A+C-N count over the national count, the national insured persons over the implied ESAW employed persons (26,113 divided by the crude rate 744.09), and the ESAW standardised rate over the crude rate. A7 summed the 20 CZ-NACE sections and six establishment-size classes against the published more-than-3-day total and recomputed rates by sex and size class where published. A8 ran sensitivity checks on trend windows (ordinary least squares slopes, descriptive only, calendar-year spacing retained), definition, sex, denominator, short-absence series, the DPP illustration, a one-case downward revision and external controls."),
    ("The 2025 report states that from 2024 DPP workers",
     "The 2025 report states that from 2024 DPP workers are excluded; footnote 3 of the full 2024 report explains that the 2024 insured data were cleaned of all DPP persons because the registration obligation introduced in July 2024 added DPP workers regardless of whether their pay qualified them for sickness insurance. According to table 16 of the ČSSZ 2024 activity report, registered employees rose from 4,670,825 at the end of 2023 to 5,629,743 at the end of 2024 (+958,918, +20.5%). Average insured employees changed little, from 4,667.9 to 4,669.4 thousand. Adding the end-2024 stock of 958,918 registrations to the 2024 average insured denominator of 4,764.8 thousand, assuming all were sickness-insured, is an upper-bound illustration: the denominator becomes 5,723.7 thousand (+20.13%), the 2024 rate 765.5 and the 2024-2025 change +21.30% against a cleaned 2025 (Figure 1D). Prorated over the half-year after July 2024 the denominator would be 5,244.3 thousand, the 2024 rate 835.5 and the change +11.14%. At 30 September 2025 ČSSZ reported 5,025,381 registered employees, of whom 4,438,074 were insured and 587,307 (11.69%) DPP workers without sickness insurance."),
    ("The 2024 and 2025 reports overlap for 2015-2024",
     "The 2024 and 2025 reports overlap for 2015-2024 (120 comparable cells). Two differed, both 2023 fatal accidents: total 78 to 77 and male 74 to 73, female stayed 4 (Table S6). The 2023 value 77 had already appeared in SÚIP 2024 and 2025 reports (74 men, 3 women); the ČSÚ 2025 report gives 77 with a different split (73 men, 4 women). ČSÚ 2024 and Eurostat 2023 still give 78. The revision moved the 2023 fatal rate from 1.64 to 1.62 per 100,000 (exact 1.6363 to 1.6153, -1.28%). Fatal accidents in 2024 (70) agreed across all five sources. If the 2024 fatal count were revised down by one to 69, the 2025 increase would be 26.09% instead of 24.29%, illustrating small-count sensitivity rather than a predicted revision; the Poisson rate ratio is 1.24 (95% CI 0.91 to 1.70)."),
    ("The report summary cites an average industry rate",
     "The report summary cites an average industry rate of 904 per 100,000 (figure 4.16). Recomputing from 42,541 more-than-3-day accidents gives 903.82, so 904 is a more-than-3-day rate, 24.71 per 100,000 (2.73%) below the all-accident rate of 928.53. The gap widened: accidents with three days of absence or less rose from 710 in 2015 (1.53% of all accidents) to 1,059 in 2024 (2.42%) and 1,163 in 2025 (2.66%), +63.80% since 2015 and +9.82% since 2024, while more-than-3-day accidents fell 0.50% in 2024-2025."),
    ("In 2025 the 20 CZ-NACE sections summed exactly",
     "In 2025 the 20 CZ-NACE sections summed exactly to 42,541 more-than-3-day accidents (women 15,086). Manufacturing 14,558 (34.22%), wholesale and retail trade 5,161 (12.13%), transport and storage 4,178 (9.82%), health and social work 3,380 (7.95%) and construction 3,065 (7.20%) led counts, the top three covering 56.2%. Rates per 100,000 insured persons in each section were highest in agriculture (2,378), water supply and waste (2,171), mining (1,745), transport (1,450) and manufacturing (1,304), lowest in finance (71), information and communication (95) and professional activities (161), a 33.5-fold range. The six size classes summed exactly to 42,541: 500 or more 12,761 (30.00%), 1-49 11,167 (26.25%), 100-249 7,733 (18.18%), 50-99 6,094 (14.33%), 250-499 4,526 (10.64%) and self-employed 260 (0.61%). Women made up 41.91% in the largest class and 11.15% among the self-employed. In 2024-2025 the all-accident rate fell 0.30% for men (1,225.84 to 1,222.17) and rose 3.50% for women (623.73 to 645.54); women's accidents rose 2.35% and men's fell 1.62%."),
    ("In 2023 the ESAW standardised non-fatal rate",
     "In 2023 the ESAW standardised non-fatal rate was 676.8 per 100,000 employed persons [23]. The national more-than-3-day rate was 891.56 and the all-accident rate 912.04, so ESAW was 24.09% below the more-than-3-day rate (ratio 0.7591). The ratio factorised exactly: numerator factor 0.6144 (ESAW A+C-N count 26,113 against 42,500 national), denominator-scope factor 1.3583 (4,766,900 national insured persons across all sectors against 3,509,387 implied ESAW employed persons in A+C-N, combining sector coverage with the insured-versus-employed difference) and standardisation factor 0.9096 (676.8 against crude 744.09), product 0.7591. The numerator splits into 0.8415 (ESAW total 35,762 against 42,500) and 0.7302 (26,113 against 35,762). The ESAW total matched SÚIP within one case in 2023 (35,762 against 35,763) and exactly in 2024 (35,874), while SÚIP 2024 (35,874) was 16.10% below 42,756 and SÚIP 2025 (36,076) 15.20% below 42,541; the sources do not explain the residual gap between inspection-reported and sickness-insurance-counted accidents."),
    ("In 2024 the ESAW standardised rate was 669.81",
     "In 2024 the ESAW standardised rate was 669.81 against a national more-than-3-day rate of 897.33 (ratio 0.7464, -25.36%), factors 0.5856, 1.3788 and 0.9244. From 2015 to 2024 ESAW fell 30.81% (968.02 to 669.81) while the national more-than-3-day rate fell 11.35% (1,012.23 to 897.33), the gap widening from -4.37% to -25.36%. The fatal comparison ran opposite: the ESAW standardised fatal rate (hsw_mi01) was 2.04 in 2023 and 2.14 in 2024 against national rates of 1.62 and 1.47, 25.93% and 45.58% higher (Table S6, Figure 2)."),
    ("First, the 2024-2025 rise in the Czech all-accident rate",
     "First, the 2024-2025 rise in the Czech all-accident rate (+0.98%) occurred while accidents fell (-0.25%) and is arithmetically attributable to a 1.22% fall in insured persons. With the 2024 insured count the 2025 rate would have been 917.2 per 100,000. Second, the 2024 DPP cleaning could materially change the 2024-2025 comparison. Adding all 958,918 end-2024 DPP registrations to the 2024 average denominator as an upper bound raises the denominator by 20.13%, lowers the 2024 rate to 765.5 and gives a change of +21.30% (half-year prorated +11.14%). Third, the two editions and five sources agree almost perfectly, yet one cell changed: 2023 fatal accidents moved from 78 to 77, SÚIP had already reported 77 and Eurostat still reports 78. Fourth, the national rate definitions and the international indicator differ in quantified ways. The value of 904 quoted in the report is a more-than-3-day rate, 24.71 per 100,000 below the all-accident rate, and the ESAW 2023 figure of 676.8 is 24.09% below the national more-than-3-day rate through three multiplicative factors, while ESAW fatal rates run 25.93% higher."),
    ("Analysts using the Czech series",
     "Analysts using the Czech series should state the definition (all accidents or more-than-3-day), the denominator (total insured or employees only) and the report edition (2024 or 2025), and report numerator and denominator alongside any rate. Segmented windows fit better than one full-period slope: the decline is concentrated in 2015-2019 and the series is flat from 2022 to 2025. ESAW standardised rates should not be substituted for national rates: the gap is created by narrower ESAW numerator scope (0.6144), slightly widened by standardisation (0.9096) and partly offset by the larger national insured denominator relative to the implied ESAW employed denominator (1.3583), while the fatal comparison runs opposite. The audit protocol (cross-edition reconciliation, denominator decomposition, insurance-rule tracing) transfers to other insurance-based systems."),
    ("In the 2025 cross-section only",
     "In the 2025 cross-section only, manufacturing, wholesale and retail trade, transport, construction and health and social work have the largest counts, while agriculture, water supply and mining have the highest rates per 100,000 insured persons. The 1-49 employee class holds 26.25% of more-than-3-day accidents and the largest establishments 30.00%, so smaller-enterprise interventions remain relevant alongside large-employer programmes; these are descriptive distributions, not trends. Injury severity differs across workplace settings [4], and prevention depends on reliable counts. Surveillance agencies could publish revision logs, both rate definitions, the short-absence series and the effect of insurance rule changes, following reporting-bias checklists [9]."),
    ("The audit used published aggregate tables only",
     "The audit used published aggregate tables only, did not use individual or firm records, did not estimate true incidence and makes no causal attribution to policy. Official insured DPP values for 2015-2023 are unpublished, so a small residual break around 2023-2024 cannot be ruled out; the DPP illustration adds an end-2024 stock to an annual average, assumes all registrations were insured and linear accrual from July 2024 when prorated, and therefore bounds rather than reconstructs the uncleaned denominator. The 2023 fatal revision is undocumented, sector and size tables exist only for 2025, ESAW 2025 is unpublished, and death is a small-count outcome (70 to 87 per year) whose one-case changes alter annual percentages. The search covered OpenAlex, Crossref and PubMed but not Scopus, Web of Science, Embase or Czech-language databases, and closest papers were not read in full, so prior Czech-language audits may have been missed. Findings describe the Czech system; the protocol transfers but the numerical reading rules do not."),
    ("Czech work accident statistics are usable",
     "Czech work accident statistics are usable for medium-term monitoring, but the 2015-2025 series carries four measurement features that change how single-year changes should be read: a shrinking insured denominator, the 2024 cleaning of DPP workers, a 2023 fatal revision and two rate definitions differing from the ESAW standardised measure. In the published rate, the 2024-2025 rise in the all-accident rate (+0.98%) is arithmetically attributable to fewer insured persons rather than more counted accidents; the audit cannot exclude a simultaneous change in true incidence. Users should report definition, denominator and edition with the rate, and agencies should publish revision logs and both numerator and denominator."),
    ("**Results** All work accidents fell",
     "**Results** All work accidents fell 0.25% (43,815 to 43,704) in 2024-2025 while insured persons fell 1.22% (4,764.8 to 4,706.8 thousand), so the rate rose 0.98% (919.56 to 928.53 per 100,000), driven by the denominator (log effect +0.01225) not the numerator (-0.00254). Adding all 958,918 end-2024 DPP registrations as an upper bound gives a 2024 rate of 765.5 and a change of +21.30% (half-year prorated 835.5, +11.14%). Of 120 overlapping cells, two changed: 2023 fatal accidents fell from 78 to 77, which SÚIP already reported while Eurostat reports 78. The report's 904 reflected the more-than-3-day definition, 24.71 per 100,000 below the all-accident rate. In 2023 the ESAW standardised rate (676.8) was 24.09% below the national rate (891.56), the product of numerator (0.6144), denominator-scope (1.3583) and standardisation (0.9096) factors, while ESAW fatal rates were 25.93% higher."),
]
lines = text.splitlines()
for prefix, new_para in para_edits:
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, (prefix, len(idx))
    lines[idx[0]] = new_para
text = "\n".join(lines) + "\n"

# ---- replace figure legends with updated captions from figure_captions.md
cap_text = CAP.read_text(encoding="utf-8")
cap_body = cap_text.split("# Figure captions", 1)[1].strip()
cap_paras = [p.strip() for p in cap_body.split("\n\n") if p.strip()]
assert len(cap_paras) == 2
embed1 = "![Figure 1](figures/Figure1_Czech_rates_denominator_decomposition.png)"
embed2 = "![Figure 2](figures/Figure2_Czech_ESAW_gap_factors.png)"
legends_block = f"{cap_paras[0]}\n\n{embed1}\n\n{cap_paras[1]}\n\n{embed2}\n"
i1 = text.index("### Figure legends")
i2 = text.index("## Tables") if "## Tables" in text else len(text)
# figure legends sit at the end of the file; replace everything after the heading
assert text.index("**Figure 1. Czech work accident rates") > i1
text = text[:i1] + "### Figure legends\n\n" + legends_block

# ---- references: split body / refs, map citations old->new, write new 20-ref block
m_ref = text.index("## References")
m_tables = text.index("## Tables")
body = text[:m_ref]
refs_old = text[m_ref:m_tables]
tail = text[m_tables:]

OLD_TO_NEW = {1: 1, 2: 2, 3: 3, 4: 4, 6: 5, 9: 6, 11: 7, 12: 8, 13: 9, 14: 10,
              15: 11, 16: 12, 17: 13, 18: 14, 20: 17, 21: 18, 22: 19, 23: 20}
REMOVED = {5, 7, 8, 10}


def map_bracket(m):
    inner = m.group(1).strip()
    out = []
    for part in inner.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            assert n not in REMOVED, f"removed citation {n} still present in: {m.group(0)}"
            assert n in OLD_TO_NEW, f"unmapped citation {n}"
            out.append(OLD_TO_NEW[n])
    out = sorted(set(out))
    return "[" + ",".join(str(x) for x in out) + "]"


body = re.sub(r"\[([0-9,\-–\s]+)\]", map_bracket, body)
body = body.replace("{C19A}", "[15]").replace("{C19B}", "[16]")
assert "{" not in body

new_refs = """## References

1. Český statistický úřad, Státní úřad inspekce práce. Pracovní neschopnost pro nemoc a úraz v České republice 2025. Prague: ČSÚ; 2026 (code 260004-25). Available from: https://csu.gov.cz/docs/107508/9c607d15-1a7d-b93a-f9b5-f486d0b11954/26000425p2.pdf?version=1.1
2. Český statistický úřad, Státní úřad inspekce práce. Pracovní neschopnost pro nemoc a úraz v České republice 2024. Prague: ČSÚ; 2025 (code 260004-24). Excerpt available from: https://csu.gov.cz/docs/107508/041bde57-2368-2444-6224-3c3845755ba7/26000424p2a.pdf?version=1.2; full edition available from: https://csu.gov.cz/docs/107508/7e8f328a-cec4-245e-3097-72762669abb4/26000424p2.docx?version=1.2
3. Eurostat. Accidents at work statistics [Internet]. Luxembourg: Eurostat; 2026 [cited 2026 Dec 29]. Available from: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_statistics
4. Ratanachina J, Hirayama A, Kitamura T, Kiyohara K, Kawasaki R. Workplace and age associated with severity of occupational injuries and cardiovascular emergencies: a nationwide study in Japan. J Public Health (Oxf). 2026;48(4):898-907. doi:10.1093/pubmed/fdag073
5. Parreño SJE. Epidemiological anomaly detection in Philippine public health surveillance data through Newcomb-Benford analysis. J Public Health (Oxf). 2024;46(3):e483-e493. doi:10.1093/pubmed/fdae062
6. Dharmarajan S, Bhide P, Kar A. Sources of bias in studies reporting birth prevalence of congenital anomalies: a scoping review and reporting checklist. J Public Health (Oxf). 2025;47(1):e38-e55. doi:10.1093/pubmed/fdae299
7. Krügerová M, Kozieł M, Martiníková J. Legal aspects and statistics of work injuries in the Czech Republic. Multidiscip Asp Prod Eng. 2018;1(1):595-601. doi:10.2478/mape-2018-0075
8. Nedělka T, Vieira C, Faria H, Laranjeira P. Comparative analysis of legal framework on work accidents and occupational diseases in Czech Republic and in Portugal. In: International Symposium on Occupational Safety and Hygiene: Proceedings Book of the SHO2025. 2025:1-10. doi:10.24840/978-989-54863-7-3_0001-0010
9. Hollá K, Ďaďová A, Hudáková M, Valla J, Cidlinová A, Osvaldová LM. Causes and circumstances of accidents at work in the European Union, Slovakia and Czech Republic. Front Public Health. 2023;11:1118330. doi:10.3389/fpubh.2023.1118330
10. Koštuříková I. The effect of changes in sickness insurance on incapacity for work in selected regions of the Czech Republic. Acta Univ Agric Silvic Mendelianae Brun. 2016;64(3):961-969. doi:10.11118/actaun201664030961
11. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. J Clin Epidemiol. 2008;61(4):344-349. doi:10.1016/j.jclinepi.2007.11.008
12. Státní úřad inspekce práce. Analytická zpráva o pracovní úrazovosti v České republice v roce 2025. Opava: SÚIP; 2026. Available from: https://suip.gov.cz/documents/20142/43692/Analyticka_+zprava_o_pracovni_urazovosti_v_CR_v_2025.pdf/880b6fca-1243-9e6a-627b-8ae8e46feacd?t=1784295500634
13. Státní úřad inspekce práce. Analytická zpráva o pracovní úrazovosti v České republice v roce 2024. Opava: SÚIP; 2025. Available from: https://suip.gov.cz/documents/20142/43692/Analyticka_+zprava_o_pracovni_urazovosti_v_CR_v_2024.pdf/ebaca11a-eb11-7a86-690b-8225c3b5bd4a?t=1763109992699
14. Česká správa sociálního zabezpečení. Zpráva o činnosti ČSSZ za rok 2024. Prague: ČSSZ; 2025. Available from: https://www.cssz.cz/documents/20143/99593/Zpr%c3%a1va%20o%20%c4%8dinnosti%20%c4%8cSSZ%20za%20rok%202024.pdf/c782c63d-19e1-2854-38d3-55dea4505efe
15. Česká správa sociálního zabezpečení. Vybrané statistické ukazatele z oblasti nemocenského pojištění, 2024. Prague: ČSSZ; 2024. Available from: https://www.cssz.cz/documents/20143/2706411/3%20Ukazatele%20z%c3%a1%c5%99%c3%ad%202024.pdf/fa0686a7-c771-d260-94a7-78a397eef17c
16. Česká správa sociálního zabezpečení. Vybrané statistické ukazatele z oblasti nemocenského pojištění, September 2026. Prague: ČSSZ; 2026. Available from: https://www.cssz.gov.cz/documents/20143/3286322/3%20Ukazatele%20z%C3%A1%C5%99%C3%AD%202026.pdf/a8211605-5c1c-d13c-c387-178b85a53c1c
17. Ministerstvo práce a sociálních věcí. Analýza vývoje nemocenského pojištění 2024. Prague: MPSV; 2025. Available from: https://www.mpsv.cz/cms/documents/412fc2b2-76da-d818-7358-de3c0e467a1a/Anal%C3%BDza+v%C3%BDvoje+nemocensk%C3%A9ho+poji%C5%A1t%C4%9Bn%C3%AD+2024+%281%29.pdf?t=1738330062040
18. Eurostat. Accidents at work - non-fatal accidents at work by NACE activity and severity [dataset hsw_n2_01]. 2026 [cited 2026 Dec 29]. Available from: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_n2_01?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024
19. Eurostat. Accidents at work - fatal accidents at work by NACE activity [dataset hsw_n2_02]. 2026 [cited 2026 Dec 29]. Available from: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_n2_02?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024
20. Eurostat. Accidents at work - incidence rates of non-fatal and fatal accidents at work by NACE activity and severity [dataset hsw_mi01]. 2026 [cited 2026 Dec 29]. Available from: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_mi01?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024

"""
text = body + new_refs + tail

V03.write_text(text, encoding="utf-8", newline="\n")
lines = text.splitlines()
print("wrote", V03)
print("bytes", V03.stat().st_size, "lines", len(lines), "sha256", hashlib.sha256(V03.read_bytes()).hexdigest())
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
