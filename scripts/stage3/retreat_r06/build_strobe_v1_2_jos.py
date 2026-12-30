# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v1.2_JOS.md for Manuscript_en_v1.2_JOS.md (330 lines).

R-06 step 3 U4 gate chain item 12: STROBE checklist for the Journal of Official
Statistics version 1.2 manuscript (v1.2 minor revision after Gate B v1.1). Anchor
lines are asserted against the manuscript before writing. Counts must be 34
sub-items, 33 Reported, 1 Not applicable (6b), 0 Partial.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
MS = S3 / "Manuscript_en_v1.2_JOS.md"
OUT = S3 / "STROBE_checklist_en_v1.2_JOS.md"

ms = MS.read_text(encoding="utf-8")
lines = ms.splitlines()
assert len(lines) == 330, len(lines)
ms_sha = hashlib.sha256(MS.read_bytes()).hexdigest()
assert ms_sha == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d", ms_sha

# --- anchor assertions: every cited line must carry the expected text ---
anchors = {
    1: "# Auditing the quality of official work accident statistics",
    5: "Work accident statistics depend on reporting rules",
    7: "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents",
    9: "## 1. Introduction",
    11: "Official statistics on work accidents are used for prevention targeting",
    17: "Previous work on Czech work accidents",
    19: "The article asks four questions",
    23: "## 2. Data, definitions and production chain",
    27: "We audited published aggregate official statistics",
    33: "The 2025 report applies the Labour Code definition",
    35: "The ESAW non-fatal indicator covers NACE sections A and C-N",
    39: "### 3.1 The eight-procedure framework",
    41: "The audit framework consists of eight procedures",
    45: "Let A_t denote the accident count",
    53: "The numerator effect is ln(A_t / A_{t-1})",
    65: "Procedure P4 compares the 2024 and 2025 editions",
    69: "Let R_E denote the ESAW standardised non-fatal rate",
    73: "The three factors are the numerator factor",
    79: "Administrative totals are not survey estimates",
    83: "Procedure P8 runs eight groups of sensitivity analyses",
    85: "Two further external official benchmarks use the frozen Eurostat extracts",
    91: "Between 2015 and 2025 the published all-accident count fell",
    103: "Adding the end-2024 stock of 958,918 registrations",
    107: "The 2024 and 2025 editions overlap for 2015-2024",
    113: "The report cites an average industry rate of 904",
    115: "In 2025 the 20 CZ-NACE sections summed exactly",
    119: "In 2023 the ESAW standardised non-fatal rate was 676.8",
    121: "Cross-source checks place the ESAW total",
    123: "From 2015 to 2024 the ESAW standardised rate fell",
    127: "Two external official benchmarks drawn from Eurostat",
    131: "The fatal benchmark reverses the non-fatal pattern",
    133: "Second, the implied ESAW employed-person denominator",
    137: "Table 2, Panel B, and Supplementary Tables S1-S7 summarise",
    139: "Poisson-based 95% intervals describe the small-count uncertainty",
    143: "### 5.1 Main findings",
    145: "Four findings answer the questions posed in Section 1",
    149: "For producers, the audit yields six concrete dissemination practices",
    151: "For users, the audit yields five reading rules",
    153: "The audit framework transfers to other producers of official statistics",
    159: "### 5.4 Limitations",
    161: "The audit used published aggregate tables only",
    165: "Czech work accident statistics are usable for medium-term monitoring",
    167: "## 7. Declarations",
    169: "Ethics approval. This study used publicly available aggregate official statistics",
    171: "Funding. None.",
    173: "Competing interests. None declared.",
    175: "Data availability. All source files are publicly available official statistics",
    177: "AI use disclosure. Generative AI was used for language editing and code drafting",
    179: "Author contributions. The author designed the audit",
    181: "## Tables",
    183: "### Table 1. Work accidents, insured persons and rates",
    199: "Note: Counts are printed values from table 4.12",
    201: "### Table 2. Decomposition of the 2024-2025 all-accident rate change",
    229: "### Table 3. External official benchmarks",
    270: "### Figure legends",
    272: "Figure 1. Czech work accident rates",
    275: "Figure 2. Czech national rates",
    278: "### Supplementary material",
    280: "Supplementary Tables S1-S7 present",
    282: "## References",
    284: "Balk, B. M. 2025.",
    330: "von Elm, E., D. G. Altman",
}
for ln, prefix in anchors.items():
    assert lines[ln - 1].startswith(prefix), (ln, lines[ln - 1][:90], prefix)

# --- structural counts recomputed from the manuscript ---
m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", ms, re.S)
assert m is not None
abstract = m.group(1).strip()
assert "\n\n" not in abstract
abstract_words = len(abstract.split())
keywords = [k.strip() for k in m.group(2).split(";")]
assert abstract_words == 139, abstract_words
assert len(keywords) == 6, len(keywords)
refs_block = ms[ms.index("## References"):]
ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
assert len(ref_lines) == 24, len(ref_lines)
jos_self = [l for l in ref_lines if "*Journal of Official Statistics*" in l]
assert len(jos_self) == 5, len(jos_self)
table_heads = [l for l in lines if l.startswith("### Table ")]
assert len(table_heads) == 3, len(table_heads)
fig_heads = [l for l in lines if re.match(r"^Figure \d+\. ", l)]
assert len(fig_heads) == 2, len(fig_heads)
assert len([l for l in lines if re.match(r"^## \d+\. ", l)]) == 7
assert "13 official files" in ms and "two frozen Eurostat extracts" in ms
assert "Supplementary Tables S1-S7" in ms
assert "manuscript en v1.2" not in ms.lower()
assert "**Keywords" not in ms and "**Funding" not in ms
assert "the author is responsible for the content" in ms
assert "the authors are responsible" not in ms
assert "The first author" not in ms and "The corresponding author" not in ms

# --- checklist rows ---
ITEMS = [
    ("1a", "Indicate the study's design with a commonly used term in the title or the abstract",
     "Title (line 1); Abstract (line 5); Section 2.2 (line 35)", "Reported",
     "The title names the audit of official statistics quality (denominators, definitional breaks, revisions and the national-ESAW gap), the abstract names the eight-procedure audit framework, and Section 2.2 states that reporting follows the STROBE statement adapted to aggregate tables. The work is described as a measurement audit of published aggregate tables"),
    ("1b", "Provide in the abstract an informative and balanced summary of what was done and what was found",
     "Abstract (line 5)", "Reported",
     "Single-paragraph abstract of 139 words reporting the data (13 frozen official files and two Eurostat benchmark extracts), the framework, the four core findings (0.98% rate change against 0.25% fall in accidents, 21.30% DPP scenario change, 2 of 120 revised cells, 24.09% national-ESAW gap and 54.88% EU-27 shortfall) and the producer recommendations (revision logs, both rate definitions and numerator and denominator)"),
    ("2", "Explain the scientific background and rationale for the investigation being reported",
     "Introduction, paragraphs 1-4 (lines 11-17)", "Reported",
     "National series uses and statistical quality properties, the Czech production chain, the two instructive features (insurance denominator with the 2024 DPP exclusion; two national rate definitions) and the literature gap"),
    ("3", "State specific objectives, including any prespecified hypotheses",
     "Introduction, paragraph 5 (line 19)", "Reported",
     "Four audit questions stated, with the descriptive design declared (no incidence estimate, no causal test, no generalisation beyond the published Czech aggregates)"),
    ("4", "Present key elements of study design early in the paper",
     "Section 2.1 (line 27)", "Reported",
     "Aggregate-table measurement audit, published table cell and annual series as the unit of analysis, no individual-level records"),
    ("5", "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
     "Section 2.1 (line 27); Section 4.1 (line 91)", "Reported",
     "Czech Republic, annual series 2015-2025, 13 official files frozen 29 December 2026 and two Eurostat benchmark extracts frozen 30 December 2026"),
    ("6a", "Give the eligibility criteria, and the sources and methods of selection of participants",
     "Section 2.1 (line 27); Section 2.2 (line 33); Section 3.4 (line 65); Supplementary Table S5", "Reported",
     "All published years, rows and cells of the annual report, the SÚIP and ČSSZ reports, the MPSV analysis and the Eurostat datasets were included; no year or cell excluded. Procedure P5 compares 2023-2024 fatal counts across the five sources and compares the 2025 fatal count of 87 between the two 2025 national reports"),
    ("6b", "For matched studies, give matching criteria and the number of individuals in each group",
     "Not applicable (aggregate tables only); Section 3.4 (line 65); Results (lines 91-139); Supplementary Tables S1-S7",
     "Not applicable",
     "No matched design and no individual participants; cell-level analogue is 11 years x 12 cells = 132 annual-report cells, 120 overlap cells, 20 NACE sections, six size classes and 15 frozen source files (13 official files, comprising 10 national files and three Eurostat ESAW extracts, plus two Eurostat benchmark extracts)"),
    ("7", "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers as applicable",
     "Section 3.1 (line 41); Subsections 3.2-3.7 (lines 43-85)", "Reported",
     "Outcomes defined: published and recomputed rates, component closure, revision cells, numerator and denominator effects, DPP counterfactual and ESAW factorisation. No confounders because no causal model"),
    ("8", "For each variable of interest, give sources of data and details of methods of assessment",
     "Section 2.1 (line 27); Section 2.2 (line 33); Tables 1-3 notes; Supplementary Tables S1-S7", "Reported",
     "Sources, coverage, formulas and derived quantities given; Supplementary Table S5 lists the frozen sources with SHA-256 hashes"),
    ("9", "Describe any efforts to address potential sources of bias",
     "Section 3.7 (line 85); Subsection 5.4 (line 161)", "Reported",
     "Independent stage-2 script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure); closure checks, cross-edition and cross-source comparison, eight sensitivity groups, external benchmarks and stated limits"),
    ("10", "Explain how the study size was arrived at",
     "Section 2.1 (line 27); Section 3.4 (line 65)", "Reported",
     "Complete enumeration of published tables and years, with no sampling calculation"),
    ("11", "Explain how quantitative variables were handled in the analyses",
     "Section 3.2 (lines 45-53); Section 3.6 (line 79); Table 2 and Supplementary Tables S1-S7", "Reported",
     "Rates recomputed from counts, percentage changes to two decimals, log decomposition, counterfactual, closure sums, exact factor identity and Poisson-based intervals. No imputation"),
    ("12a", "Describe all statistical methods, including those used to control for confounding",
     "Section 3.1 (line 41); Subsections 3.2-3.7 (lines 43-85)", "Reported",
     "Descriptive reconciliation, log decomposition, counterfactual, closure sums, OLS trend slopes, exact factorisation and Poisson-based intervals. No confounding control because no causal claim"),
    ("12b", "Describe any methods used to examine subgroups and interactions",
     "Section 3.7 (line 83); Section 4.5 (line 115)", "Reported",
     "Sex, 20 CZ-NACE sections and six establishment-size classes analysed; no interaction tests"),
    ("12c", "Explain how missing data were addressed",
     "Section 2.2 (line 33); Section 4.3 (line 103); Subsection 5.4 (line 161)", "Reported",
     "Missing official values stated (insured DPP counts for 2015-2023 unpublished, ESAW 2025 unpublished, sector and size tables only for 2025); no imputation"),
    ("12d", "If applicable, describe analytical methods taking account of sampling strategy",
     "Section 2.1 (line 27); Section 3.6 (line 79)", "Reported",
     "No sampling: complete enumeration of published tables and years, and administrative totals are not survey estimates, so no sampling strategy applies"),
    ("12e", "Describe any sensitivity analyses",
     "Section 3.7 (line 83); Section 4.8 (lines 137-139); Table 2", "Reported",
     "Eight groups: trend windows, definition, sex, employees-only denominator, short-absence series, DPP counterfactual, one-case fatal revision and external controls, plus Poisson-based intervals"),
    ("13a", "Give the numbers of individuals at each stage of the study",
     "Section 3.4 (line 65); Section 4.5 (line 115); Supplementary Tables S1-S7", "Reported",
     "Cell-level counts: 11 years, 120 overlap cells, 20 NACE sections, six size classes and 15 frozen source files (13 official files and two Eurostat benchmark extracts)"),
    ("13b", "Give reasons for non-participation at each stage",
     "Section 2.1 (line 27); Section 4.6 (line 121); Subsection 5.4 (line 161)", "Reported",
     "No cell excluded. ESAW NACE allocations are incomplete, with 4,048 of 35,762 in 2023 and 5,128 of 35,874 in 2024 unallocated"),
    ("13c", "Consider use of a flow diagram",
     "Section 2.1 (line 27); Section 3.4 (line 65); Table 1", "Reported",
     "No participant flow. The source-to-panel structure is given in Supplementary Table S5 and the cell audit in the text"),
    ("14a", "Give characteristics of study participants and information on exposures and potential confounders",
     "Results (lines 91-139); Tables 1-3 and Supplementary Tables S1-S7", "Reported",
     "Annual counts, rates, deaths, sector and size values and source characteristics tabulated"),
    ("14b", "Indicate the number of participants with missing data for each variable of interest",
     "Section 2.2 (line 33); Section 4.3 (line 103); Subsection 5.4 (line 161)", "Reported",
     "Official insured DPP values for 2015-2023 are unpublished, ESAW 2025 is unpublished, and sector and size tables exist only for 2025"),
    ("14c", "Summarise follow-up time",
     "Section 2.1 (line 27); Section 4.1 (line 91); Section 4.6 (line 123)", "Reported",
     "No follow-up period applies. The series covers 11 years (2015-2025) and ESAW covers 2015-2024"),
    ("15", "Report numbers of outcome events or summary measures over time",
     "Results (lines 91-139); Table 1; Figure legends (lines 272-276); Supplementary Table S1", "Reported",
     "Annual levels, changes, revision cells, factor values and external comparisons reported over time"),
    ("16a", "Give unadjusted estimates and, if applicable, confounder-adjusted estimates",
     "Results (lines 91-139); Tables 1-3 and Supplementary Table S6", "Reported",
     "Unadjusted published and recomputed values only. No confounding adjustment claimed"),
    ("16b", "Report category boundaries when continuous variables were categorized",
     "Section 2.2 (line 33); Section 4.5 (line 115); Section 4.6 (line 121)", "Reported",
     "Years 2015-2025, 20 CZ-NACE sections, six establishment-size classes, absence thresholds >3 days, hospitalisation >5 days, death within one year"),
    ("16c", "If relevant, consider translating estimates of relative risk into absolute risk for a meaningful time period",
     "Results (lines 91-139); Table 2", "Reported",
     "No relative risk estimated. Absolute counts, percentage changes and rates per 100,000 reported"),
    ("17", "Report other analyses done, e.g. analyses of subgroups and interactions, sensitivity analyses",
     "Section 4.7 (lines 125-133); Section 4.8 (lines 135-139); Table 3 and Supplementary Tables S1-S7", "Reported",
     "Eight sensitivity groups; sector, size and sex subgroups are main analyses; external Eurostat and LFS benchmarks reported separately, including the 2015 national fatal comparison (2.91 against 2.65, +9.81%)"),
    ("18", "Summarise key results with reference to study objectives",
     "Subsection 5.1 (lines 143-145)", "Reported",
     "Four findings stated against the four audit questions"),
    ("19", "Discuss limitations of the study, taking into account sources of potential bias or imprecision",
     "Subsection 5.4 (lines 159-161)", "Reported",
     "Limitations listed: aggregate level, unpublished insured DPP history, undocumented revision reason, 2025-only sector tables, ESAW lag, small fatal counts, Poisson intervals not sampling error, implied denominator 5.25% to 7.88% below LFS, fatal gap not decomposed, search scope and no causal inference"),
    ("20", "Give a cautious overall interpretation of results considering objectives, limitations, multiplicity of analyses, similar studies, and other relevant evidence",
     "Subsection 5.1 (lines 143-145); Subsection 5.2 (lines 147-153); Subsection 5.4 (lines 159-161)", "Reported",
     "Comparison with Czech and international literature, differences stated as measurement features without causal attribution"),
    ("21", "Discuss the generalisability (external validity) of the study results",
     "Subsection 5.2 (lines 151-153); Subsection 5.4 (line 161)", "Reported",
     "The audit framework transfers to other producers of official statistics that publish aggregate tables from insurance-based registers, while the numerical reading rules apply to the audited Czech products and do not generalise"),
    ("22", "Give the source of funding and the role of the funders for the present study",
     "Section 7, Declarations (lines 167-179)", "Reported",
     "No funding received and no competing interests"),
]

assert len(ITEMS) == 34
nums = [it[0] for it in ITEMS]
assert nums == ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18", "19",
                "20", "21", "22"], nums
n_reported = sum(1 for it in ITEMS if it[3] == "Reported")
n_na = sum(1 for it in ITEMS if it[3] == "Not applicable")
n_partial = sum(1 for it in ITEMS if it[3] == "Partial")
assert (n_reported, n_na, n_partial) == (33, 1, 0), (n_reported, n_na, n_partial)

header = (
    "# STROBE checklist for the quality audit of Czech work accident statistics, 2015-2025 (Journal of Official Statistics version 1.2)\n\n"
    "Reference: von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. J Clin Epidemiol. 2008;61(4):344-349. doi:10.1016/j.jclinepi.2007.11.008\n\n"
    "Manuscript: `Manuscript_en_v1.2_JOS.md` (330 lines, SHA-256 " + ms_sha + "). "
    "Study type: cross-source measurement audit of publicly available aggregate official statistics, with no individual-level data. "
    "STROBE was designed for observational studies of individual participants. In this aggregate-table audit, items about participants were recast for table cells and are reported with the cell-level analogue, or marked not applicable where no participant analogue exists (item 6b, with the cell-level analogue stated in the note). "
    "Counts: 34 sub-items, 33 Reported, 1 Not applicable (6b), 0 Partial. "
    "Reported among applicable sub-items: 33/33 (100%); reported among all 34 sub-items: 33/34 (97.1%).\n\n"
    "| Item | Recommendation | Section and line (Manuscript_en_v1.2_JOS.md) | Status | Note |\n"
    "|---|---|---|---|---|\n"
)
rows = []
for num, rec, sec, status, note in ITEMS:
    assert "|" not in rec and "|" not in sec and "|" not in note
    rows.append(f"| {num} | {rec} | {sec} | {status} | {note} |")

note = (
    "\n\nNote on the aggregate-table analogue of item 6b: no individuals were studied, so there are no participants to count or lose at stages. "
    "The relevant enumeration is the full set of published cells and series, given in Table 1 and Results (11 years, 12 cells per year in table 4.12, 120 overlap cells between editions, 20 NACE sections, six size classes and 15 frozen source files: 13 official files, comprising 10 national files and three Eurostat ESAW extracts, plus two Eurostat benchmark extracts). "
    "All values are published values and no cell was excluded. Item 12d is marked Reported with the explicit statement that no sampling strategy applies (complete enumeration); "
    "item 14c is marked Reported because no follow-up period applies. The manuscript is the anonymized Journal of Official Statistics version 1.2, built from version 1.1 by applying the Gate B v1.1 comments, with 139-word abstract, 6 keywords, 5,983-word main text, 24 references (5 JOS self-cites), 3 tables and 2 figures, and contains no author identity or repository address. Line numbers refer to the 330-line Manuscript_en_v1.2_JOS.md, in which References begin at line 282.\n"
)
out = header + "\n".join(rows) + note
OUT.write_text(out, encoding="utf-8", newline="\n")

# re-read counts from the written file as a final check
t = OUT.read_text(encoding="utf-8")
item_lines = [l for l in t.splitlines() if re.match(r"^\| \d+[a-z]? ", l)]
assert len(item_lines) == 34
assert sum(1 for l in item_lines if "| Reported |" in l) == 33
assert sum(1 for l in item_lines if "| Not applicable |" in l) == 1
assert sum(1 for l in item_lines if "| Partial |" in l) == 0
print("wrote", OUT)
print("bytes", OUT.stat().st_size, "lines", len(t.splitlines()))
print("sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("items 34, reported 33, na 1, partial 0")
print("abstract_words", abstract_words, "keywords", len(keywords), "refs", len(ref_lines), "jos", len(jos_self), "tables", len(table_heads), "figures", len(fig_heads))
