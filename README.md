# Czech work accident and DPN statistics measurement audit, 2015-2025

Reproducible measurement audit of the Czech annual work accident statistics
published by the Czech Statistical Office (CSU) and the State Labour
Inspection Office (SUIP) in the report "Pracovni neschopnost pro nemoc a uraz v
Ceske republice" (code 260004-25 for 2025 and 260004-24 for 2024), together
with the sickness-insurance (DPN) series from the Czech Social Security
Administration (CSSZ), the Ministry of Labour and Social Affairs (MPSV) and the
Eurostat ESAW datasets for the Czech Republic.

## Public archive status

This repository was updated on 2026-12-31 for the Journal of Official
Statistics submission version v1.2 (double-anonymous, title "Auditing the
quality of official work accident statistics: denominators, definitional
breaks, revisions and the national-ESAW gap in Czechia, 2015-2025"). The
manuscript was submitted to the Journal of Official Statistics on 2026-12-31
through SAGE ScholarOne Manuscripts (manuscript number JOS-2026-0358); see
`docs/submission_status_JOS_2026-12-31.md`. It contains no manuscript copy and
no author-identifying text. Working records that name the author in the local
archive are deposited here as redacted copies, with author identifiers
replaced by neutral placeholders. The earlier v0.5 archive remains available
in git history. Total files: 314 (excluding repo_manifest.json).

## What the study does

- Recomputes the 2015-2025 annual series: all work accidents fell from 46,331
  to 43,704 (-5.67%), insured persons rose from 4,507.0 to 4,706.8 thousand
  (+4.43%), and the all-accident rate fell from 1,027.98 to 928.53 per 100,000
  (-9.67%). Fatal accidents fell from 131 to 87 (-33.59%).
- Decomposes the 2024-2025 rate change: accidents fell 0.25% (43,815 to
  43,704) and insured persons fell 1.22% (4,764.8 to 4,706.8 thousand), so the
  rate rose 0.98% (919.56 to 928.53). The log numerator effect is -0.00254, the
  denominator effect +0.01225 and the net effect +0.00971; with the 2024
  insured count the 2025 rate would have been 917.2.
- Quantifies the 2024 exclusion of agreement workers (DPP) from the insured
  denominator: 958,918 end-2024 registrations added to the 2024 average
  denominator as an upper-bound illustration give 5,723.7 thousand (+20.13%),
  a 2024 rate of 765.5 and +21.30% change (half-year prorated 835.5, +11.14%).
- Compares overlapping editions and sources: of 120 overlapping cells in
  2015-2024, two changed (2023 fatal accidents 78 to 77, male 74 to 73); SUIP
  already reported 77 while Eurostat reports 78; 2024 fatal accidents (70)
  agree across five sources.
- Separates the two national rate definitions: the report figure of 904 is a
  more-than-3-day rate (recomputed 903.82), 24.71 per 100,000 (2.66%) below
  the all-accident rate of 928.53; short-absence accidents rose from 710 (2015)
  to 1,163 (2025).
- Factorises the national-ESAW gap: in 2023 the ESAW standardised non-fatal rate
  (676.8) was 24.09% below the national more-than-3-day rate (891.56), ratio
  0.7591 = numerator factor 0.6144 x denominator-scope factor 1.3583 x
  standardisation factor 0.9096; in 2024 ratio 0.7464 (-25.36%). The fatal
  comparison runs opposite: 2.04 vs 1.62 in 2023 (+25.93%) and 2.14 vs 1.47 in
  2024 (+45.58%) on the published rounded rates.
- Places the Czech series against external official benchmarks: the Czech ESAW
  non-fatal rate was 54.88% below the EU-27 in 2023 and 54.25% below in 2024,
  while a naive comparison of the national rate with the EU-27 ESAW rate
  understates the gap by 14.32 and 15.54 percentage points. An LFS denominator
  cross-check gives implied ESAW employed persons 5.25% and 7.88% below
  Eurostat LFS employment for NACE A and C-N.
- Reports the 2025 cross-section by 20 CZ-NACE sections and six establishment
  size classes, and eight sensitivity groups including external controls.

## Repository layout

- `data/panels/`: 5 derived CSV panels from the frozen official tables
  (annual panel 2015-2025 with 37 columns, 20-sector table, six size classes,
  ESAW comparison 2015-2024, ESAW industry 2024).
- `data/source_snapshots/`: 15 frozen official source files with byte sizes
  and SHA-256 hashes recorded in the stage manifests.
- `data/stage1/` and `data/stage2/`: stage 1 feasibility outputs and stage 2
  data dictionary, analysis plan, results, verification and source manifest.
- `data/benchmark/`: 4 external-benchmark files: two frozen Eurostat extracts
  (hsw_mi01 EU-27 with neighbouring countries, lfsa_egan2 employment), the
  computed benchmark JSON and its Markdown summary.
- `figures/`: the v0.5 colour figures (PNG and LZW TIFF), source CSVs, captions
  and manifest, plus `figures/JOS_v1_bw/`: 2 single-channel grayscale 600 dpi
  figures (PNG and LZW TIFF pairs), their source CSVs, captions and manifest.
- `docs/`: 42 records: STROBE checklists (JPH versions and JOS v1, v1.1,
  v1.2), supplementary tables S1-S7, number reconciliation reports (v0.5, v0.6
  and JOS v1 to v1.2), Gate A and Gate B records, Gate C record, innovation
  and journal recommendation records, argument-chain self-check, AI-use record
  and the submission status record.
- `gates/`: 44 gate outputs: quality gate report, numbers reconciliation
  JSON files, proof and Gate A/C gate logs, Gate B metadata, benchmark and
  verification results.
- `scripts/`: 166 extraction, verification, figure, reconciliation and
  gate scripts for stages 1-3 including the JOS v1.2 round in
  `scripts/stage3/retreat_r06/`. Core verifiers that carried author tokens in
  negative assertions are deposited as privacy-clean copies whose tokens are
  constructed at runtime.
- `repo_manifest.json`: byte sizes and SHA-256 hashes of every file in the
  repository (excluding the manifest itself).

## Verification summary

- Stage 2 independent verification script: 60 checks, 0 failures.
- Numeric reconciliation JOS v1.2: 127 checks, 0 failures, covering Tables 1-3
  cell by cell, the log decomposition, the DPP upper bound, revisions and
  Clopper-Pearson intervals, rate definitions, ESAW three-factor identities,
  the two Eurostat benchmark extracts and the LFS cross-check.
- STROBE v1.2 checklist: 33 items reported, 1 not applicable (item 6b, no
  sampling), applicable coverage 33/33 = 100%.
- Gate A v1.2 proof: 31 pages inspected page by page, 65 checks, 0 failures.
- Gate B v1.2: five independent vendors (DeepSeek, Zhipu GLM, Moonshot Kimi,
  Qwen, Ling), all reported no remaining P0 issues.
- Gate C v1.2: 12 files checked, 0 failures; quality gate report PASS 100/100.
- Privacy scan: 0 author-identifying tokens across all repository files.

## Reproduction notes

All values derive from the frozen official files listed in Supplementary Table
S5; no value is imputed. The stage 2 independent verification script
(`scripts/stage2/verify_stage2_cz.py`, 60 checks) rebuilds the panel sums, ESAW
factors and revision comparison; the stage 3 reconciliation scripts in
`scripts/stage3/` check the manuscript numbers against the panels; the JOS
round scripts in `scripts/stage3/retreat_r06/` rebuild the external benchmarks,
the black-and-white figures, the STROBE checklist and the numeric
reconciliation. Python 3.14 with matplotlib and Pillow is used; LaTeX or Word
is not required for the checks.

## Notes

- This repository contains no manuscript copy and no author-identifying text.
- Redacted copies carry a header line stating that author identifiers were
  replaced by placeholders; the frozen source data and result files are
  unchanged.
- Local-only files not deposited here: title page, cover letter, proof DOCX
  and PDF files, Gate B prompt and raw reply files, lock-ledger scans, and the
  two helper scripts that hold redaction literals.
- The audit describes the published Czech aggregate series; it makes no causal
  claim and does not estimate incidence.
- Rates are per 100,000 insured persons unless stated.
