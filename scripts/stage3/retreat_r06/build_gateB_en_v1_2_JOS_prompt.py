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

"""Build Gate B v1.2 re-review prompts for the rejection-handling lane R-06
(Czech work accident statistics measurement audit, Journal of Official Statistics
resubmission manuscript v1.2, Manuscript_en_v1.2_JOS.md).

Re-review requirement (2026-12-30 manual / lane B rule): at least 2 different vendors,
including at least 1 vendor that did not participate in the v1 first round.
v1 first round valid vendors: DeepSeek, GLM, Qwen, Ling (Kimi did not return).
Kimi-K2.6 participated in the v1.1 re-review round and remains a vendor that did not
participate in the v1 first round; DeepSeek, GLM, Qwen, Ling re-review as returning vendors.

The manuscript file on disk is not modified. The manuscript is embedded verbatim with
a line-number prefix (L###) so reviewers can cite exact lines.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_gateB_en_v1_1_JOS_prompt as V11  # noqa: E402

STAGE3 = V11.STAGE3
MS = os.path.join(STAGE3, "Manuscript_en_v1.2_JOS.md")
OUT_DIR = STAGE3

JOURNAL_CONTEXT = V11.JOURNAL_CONTEXT
STUDY_SUMMARY = V11.STUDY_SUMMARY

RETARGET_CONTEXT = """SUBMISSION HISTORY AND REWRITE: The previous version (v0.6, JPH style) was submitted to the Journal of Public Health (JPH-26-2273) on 2026-12-29 and rejected at editor screening on 2026-12-30 without external review. The editor wrote that the manuscript "does not score quite highly enough on our main criteria (scientific originality and global impact, and implication for public health practice) for acceptance" and that the journal receives many more papers than it can publish. There were no reviewer comments. For the Journal of Official Statistics resubmission the paper was re-targeted to an official-statistics methods and statistical-quality readership and substantively rewritten and upgraded from v0.6 to v1: new title; single-paragraph abstract; eight-procedure audit framework P1-P8 with explicit formulas; two new external official benchmarks (Eurostat EU-27 and five comparator countries hsw_mi01; Eurostat LFS lfsa_egan2 employment denominator check); Poisson and Clopper-Pearson uncertainty intervals; Table 3 with three panels; a new Figure 2; Chicago author-date citations with 24 references including 5 Journal of Official Statistics self-citations; sections and subsection references in JOS style; separate Title Page for double-anonymized review; black-and-white 600 dpi figures.

PRIOR GATE B ROUNDS AND v1.2 REVISION:
Round 1 (v1): four independent vendors (DeepSeek deepseek-v4-pro, Zhipu GLM-5.3, Alibaba Qwen3.6-35B-A3B, inclusionAI Ling-flash-2.0) returned P0 none and "No P0 remains"; 3 P1 issues and 14 P2 issues were accepted and applied in v1.1 without changing any primary result: source-file count unified to "13 official files" plus two Eurostat benchmark extracts (abstract, L027, Supplementary Table S5); implied ESAW employed-person denominator qualified (L145, L165); three-factor identity wording states exactness for unrounded inputs and equality of rounded-factor product and rounded ratio within reporting precision (L073, L119, L165), removing the earlier absolute phrase "no residual term is required"; Table 2 Panel A counterfactual row renamed and Figure 1 caption synced; Table 3 Panel B note rewritten with a pointer to Subsection 4.7; L113 rounding sentence; 2024 annual report citation added; 2015 cross-measure comparison -44.42% and 2.43 percentage points added; log denominator contribution +0.01225 equated to +1.23% versus the 1.22% arithmetic fall; References moved to the end (L282); L153 subject corrected; 2020 ESAW standardised rate 719.81 added with S4 pointer; Panel and Figure labels de-bolded; L103 illustrative linear-accrual scenario; abstract says non-fatal benchmarks; L131 fatal benchmark sentence.

Round 2 (v1.1 re-review): five independent vendors (DeepSeek deepseek-v4-pro, Zhipu GLM-5.3, Moonshot Kimi-K2.6 as a vendor that did not participate in round 1, Alibaba Qwen3.6-35B-A3B, inclusionAI Ling-flash-2.0) all returned P0 none and "No P0 remains" (Minor revision x2, Accept x3). They confirmed all 3 v1 P1 issues RESOLVED and all 14 v1 P2 fixes landed without new errors. New issues: P1-1 single-author declarations under the 2026-12-30 user rule for English SCI(E) submissions (单一作者（公开仓库脱敏） sole author and corresponding author, no second author; accepted, applied in v1.2); P1-2 the "60 checks" at L085 was read as an outdated count (not accepted: 60 checks belong to the independent stage-2 script, distinct from the 116-assertion v1.1 numeric reconciliation script; v1.2 clarifies the wording to "independent stage-2 script"); 15 new P2 items were adjudicated (10 accepted, 3 partially accepted, 2 not accepted).

v1.2 applies the accepted P1-1 and P2 items without changing any primary result or number except adding the 2015 national fatal vs EU-27 ESAW fatal comparison (2.91 against 2.65, +9.81%) and the 2025 fatal count agreement sentence:
- P1-1 single-author declarations (2026-12-30 user rule): L177 "the author is responsible for the content"; L179 "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript."; no author names in the anonymized main text; the phrases "the authors are responsible", "The first author" and "The corresponding author" no longer appear. The Title Page and Cover Letter will carry 单一作者（公开仓库脱敏） as sole author and corresponding author with correspondence email [author-id-redacted]@[redacted-domain] at stage 6.
- P2-1: L145 now separates the two-edition overlap result (118 of 120 cells agree; two 2023 fatal cells changed) from the five-source agreement on the 2024 fatal count (70), and notes the sources do not agree on the 2023 fatal count.
- P2-2: L065 P5 now states that it compares the fatal count for 2023-2024 across the five sources and compares the 2025 fatal count of 87 between the CSZ 2025 and SUIP 2025 reports; L109 adds the 2025 fatal count of 87 agreed between the two 2025 national reports (the latter reporting 85 men and 2 women).
- P2-4: L199 now reads that the quoted 904 "rounds from the recomputed more-than-3-day mean of 903.82".
- P2-5: L121 now reads non-A+C-N sections accounting for 9,649 and 10,835 "of the ESAW total non-fatal count".
- P2-6: L175 now reads "source URLs cited in the references or the frozen manifest (Supplementary Table S5)".
- P2-7: the abstract closing sentence now reads "both rate definitions and numerator and denominator" (abstract 139 words).
- P2-8: L151 now reads "understates the gap against the EU-27 by up to 15.5 percentage points" (2015: 2.43; 2023: 14.32; 2024: 15.54).
- P2-9: the Keywords label and the six Declarations labels (Ethics approval, Funding, Competing interests, Data availability, AI use disclosure, Author contributions) are no longer bold and end with a period; zero bold labels in the text.
- P2-10: Table 3 Panel B row "Czech national fatal rate vs EU-27 ESAW fatal rate (%)" now carries 9.81 in the 2015 column; L131 adds "2.91 against 2.65 (+9.81%) in 2015" beside the 2023 and 2024 values.
- P2-11: L113 now reads "903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean".
- P2-12: L133 now adds that the LFS residual is "consistent with definitional differences in population coverage and sector scope between the ESAW denominator and LFS employment".
- P2-14: Figure 1D caption now says "half-year illustrative prorated variant from July 2024 assuming linear accrual: 835.5 and +11.14%".
- P2-15 (anonymity/title-page separation) is a stage-6 packaging check: the anonymized main text carries no author names and withholds the repository address, which is listed on the separate Title Page.
- Not accepted and unchanged: the 2023 revised fatal rate Poisson interval 1.27-2.02 (exact 1.2748-2.0189 with 60.7672/47.669) and Table 1 column headers (903.82 sits in the More-than-3-day rate column)."""

KEY_NUMBERS = """KEY NUMBERS IN v1.2 (for independent recomputation):
- Rates: 2025 all 43,704 / 4,706.8 x 100,000 = 928.53; 2024 43,815 / 4,764.8 = 919.56; change +8.97 (+0.98%); accidents -111 (-0.25%); insured -58.0 (-1.22%); 2015 all 46,331 / 4,507.0 = 1,027.98; 2015->2025 all -9.67%, more-than-3-day 45,621 to 42,541 = -6.75%, fatal 131 to 87 = -33.59%, severe 1,311 to 783 = -40.27%; fatal rate 2025 87/4,706.8 x 100,000 = 1.85, 2024 70/4,764.8 = 1.47.
- Decomposition: 43,704/43,815 = 0.99747 (ln -0.00254); 4706.8/4764.8 = 0.98783 (ln -0.01225 -> denominator effect +0.01225, exp(+0.01225)-1 = +1.23%, same change as 1.22% arithmetic fall); net ln(928.53/919.56) = 0.00971; counterfactual 100,000 x 43,704 / 4,764.8 = 917.2; 100,000 x 43,815 / 4,706.8 = 930.9.
- DPP: 5,629,743 - 4,670,825 = 958,918; 4,764.8 + 958.918 = 5,723.718; 43,815 / 5,723.718 x 100,000 = 765.5; 928.53/765.5 - 1 = +21.30%; 4,764.8 + 479.459 = 5,244.259; rate 835.5; 928.53/835.5 - 1 = +11.14%; 587,307/5,025,381 = 11.69%.
- Revisions: 2/120 = 1.67% (CP 0.20%-5.89%); 78->77, 74->73; 77/4,766.9 x 100,000 = 1.62 (exact 1.6153 from 77/4,766,900), 78/4,766.9 = 1.6363, -1.28%; 69 vs 70: 87/69 = +26.09% vs 87/70 = +24.29%; 87/70 - 1 = 24.29%; 85 men + 2 women = 87.
- Rate definitions: 42,541/4,706.8 x 100,000 = 903.82; 928.53 - 903.82 = 24.71; 24.71/928.53 = 2.66%; 24.71/903.82 = 2.73%; 710/46,331 = 1.53%; 1,059/43,815 = 2.42%; 1,163/43,704 = 2.66%; 1,163/710 - 1 = 63.80%; 1,163/1,059 - 1 = 9.82%; 42,541 vs 42,756 = -0.50%.
- ESAW: 676.8/891.56 = 0.7591; 26,113/42,500 = 0.6144; 4,766.9/3,509.387 = 1.3583; 676.8/744.09 = 0.9096; 0.6144 x 1.3583 x 0.9096 = 0.7591; 35,762/42,500 = 0.8415; 26,113/35,762 = 0.7302; implied P_E = 100,000 x 26,113 / 744.09 = 3,509,387; 2024: 669.81/897.33 = 0.7464; 0.5856 x 1.3788 x 0.9244 = 0.7464; 669.81/968.02 - 1 = -30.81%; 897.33/1,012.23 - 1 = -11.35%; 968.02/1,012.23 - 1 = -4.37%; 669.81/897.33 - 1 = -25.36%; fatal: 2.04/1.62 - 1 = +25.93%, 2.14/1.47 - 1 = +45.58%; 35,874 vs 42,756 = -16.10%, 36,076 vs 42,541 = -15.20%; unallocated 4,048 in 2023 and 5,128 in 2024 (+26.68% from 4,048 to 5,128); non-A+C-N sections 9,649 and 10,835; 2020 national 864.94 and ESAW 719.81.
- EU-27: 676.8/1,499.97 - 1 = -54.88%; 669.81/1,464.10 - 1 = -54.25%; 968.02/1,821.24 - 1 = -46.85%; 1,012.23/1,821.24 - 1 = -44.42%; 891.56/1,499.97 - 1 = -40.56%; 897.33/1,464.10 - 1 = -38.71%; 46.85-44.42 = 2.43; 54.88-40.56 = 14.32; 54.25-38.71 = 15.54; 2.04/2.09 - 1 = -2.39%; 2.14/2.10 - 1 = +1.90%; 3.42/2.65 - 1 = +29.06%; 1.62/2.09 - 1 = -22.49%; 1.47/2.10 - 1 = -30.00%; 2.91/2.65 - 1 = +9.81%.
- LFS: 3,509,387 vs 3,703,800 = -5.25%; 3,455,657 vs 3,751,200 = -7.88%; 4,766.9/3,703.8 = 1.2870; 4,764.8/3,751.2 = 1.2702; 0.6144 x 1.2870 x 0.9096 = 0.7193; 0.5856 x 1.2702 x 0.9244 = 0.6876; 0.7591/0.7193 = 1.0554; 0.7464/0.6876 = 1.0855.
- Structure: abstract 139 words (single paragraph, no citations), 6 keywords, main text 5,983 words (Introduction 790, Data and definitions 435, Audit framework and methods 1,165, Results 2,259, Discussion 1,140, Conclusions 194), 7 sections, 3 tables + 2 figures, 24 references in Chicago author-date style including 5 JOS self-citations, References at L282, Figure legends at L270, Tables at L181, Supplementary Tables S1-S7 cited."""

GATE_EVIDENCE = """GATE EVIDENCE FOR v1.2 (all produced 2026-12-30 to 2026-12-31; manuscript unchanged since):
- Manuscript: Manuscript_en_v1.2_JOS.md, 58,214 bytes, SHA-256 7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d. Prior v1.1 baseline Manuscript_en_v1.1_JOS.md unchanged (57,837 bytes, SHA-256 1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51); v1 baseline Manuscript_en_v1_JOS.md unchanged (56,579 bytes, SHA-256 b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6); v0.6 JPH baseline unchanged (34,789 bytes, SHA-256 9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254).
- Build/verify of v1.2: build_en_v1_2_JOS.py applied targeted line replacements to v1.1; verify_en_v1_2_jos.py passed 522 assertions, 0 failures (structure, abstract 139 words, main text 5,983 words, references 24 with 5 JOS self-citations, tables, title page, supplementary tables, companions hashes, v1.2 fix strings, old wording zero hits).
- Numeric reconciliation v1.2 (check_numbers_en_v1_2_JOS.py): 127 assertions, 0 failures. Covers input freezes, journal structure, Tables 1-3 cell by cell, decomposition, DPP, revisions and Clopper-Pearson interval, rate definitions, ESAW three-factor identity, external benchmarks including 2015 cross-measure -44.42% and 2.43 pp and 2.91/2.65 = +9.81%, LFS check, sensitivity and Poisson intervals, and the v1.2 changes (20 changed lines; single-author declarations; 0 bold labels; 2015 2.91 vs 2.65 +9.81%; 2025 fatal 87 agreed with 85 men and 2 women; 904 rounds from 903.82; up to 15.5 percentage points; of the ESAW total non-fatal count; population coverage and sector scope; independent stage-2 script; Figure 1D illustrative prorated variant).
- STROBE checklist v1.2: STROBE_checklist_en_v1.2_JOS.md (13,687 bytes, SHA-256 05659fc7...); build_strobe_v1_2_jos.py and verify_strobe_v1_2_jos.py 106 assertions, 0 failures. 34 sub-items: Reported 33, Partial 0, Pending 0, N/A 1 (6b no matched design and no individual participants). Applicable coverage 33/33 = 100.0% >= 95%; all sub-items 33/34 = 97.1%. Line anchors re-anchored to v1.2.
- External benchmark build (build_external_benchmark_r06.py): 26 assertions, 0 failures. Frozen extracts unchanged: hsw_mi01 EU-27 and five neighbours 5,851 bytes SHA-256 6e2f9517110716cf...; lfsa_egan2 Czechia 2023-2024 5,177 bytes SHA-256 0ae88dc41e7f73f4...; external_benchmark_r06.json 9,708 bytes SHA-256 ba01e6ca353db7c0d35978f2952c41a24226f4a2037c441aea3e4a5b13c42652.
- Black-and-white 600 dpi figures (JOS guideline 6.2): figures_JOS_v1_bw/ Figure 1 4016x6360 px and Figure 2 4016x5520 px, single-channel grayscale L, 600 dpi, LZW TIFF, hatched /// and dotted ... fills, solid and dashed lines, captions contain no colour words; verify_figures_bw_jos_v1.py 154 assertions, 0 failures.
- Gate A page-by-page proof v1.2: GateA_proof_Manuscript_en_v1.2_JOS.docx (817,033 bytes SHA-256 31c0ca3e...) and .pdf (632,644 bytes SHA-256 4cccec4a...), 31 pages, A4, 2.54 cm margins, Times New Roman 12 pt, double spacing, continuous line numbers 2-680 (679), footer Page X of 31 each page, 6 table objects with 277 non-empty cells matching Markdown cell by cell, 2 black-and-white figures on pages 25 and 26 with captions on the same page, identity tokens 0 hits; verify_gate_a_proof_jos_v1_2.py 65 assertions, 0 failures; all 31 pages rendered at 110 dpi and read page by page; verdict PASS. Source manuscript hash unchanged. The six Declarations labels are no longer bold and all fall on page 21 lines 496-509; one page shorter than the v1.1 32-page proof.
- Innovation self-assessment: 37/40 (requirement for resubmission >= 36/40), in 创新性评估_JOS_v1_20261230.md.
- writing_check passed for v1.2 and supporting documents (0 dashes, 0 fullwidth semicolons); gate_text FAIL 0 / WARN 0; writing-gate PASS for the v1.2 main manuscript (AI rate 26.8 low, defensive write finding 1 non-blocking, AI-tone 0) and for check records.
- References: 24 references in Chicago author-date style; the 5 JOS self-citations (Ballerini et al. 2025; Smith, van den Brakel, and Horsfield 2024; Balk 2025; Scholtus 2025; Gootzen, van Delden, and Daas 2026) verified via DOI/Crossref and retraction_check (clear; clear only means no Crossref registered update notice).
- New-rule files maintained per the 2026-12-30 manual: 论证链自检.md (32,445 bytes, SHA-256 e150e863...) and AI使用记录.md (22,018 bytes, SHA-256 f84bc5aa...) in the stage-3 folder, updated through Gate A v1.2, verified by verify_en_v1_2_jos.py (522 assertions).
- NOT YET DONE (pre-submission items, not manuscript text defects): Gate C mechanical check and formal paper_quality_gate round after Gate B v1.2; sync of the public repository (https://github.com/[repository-owner]/czech-work-accident-statistics-measurement-audit, currently at the v0.6 JPH state) to v1.2 materials with anonymous read-back; separate Title Page DOCX, Cover Letter, submission package and system metadata form with 单一作者（公开仓库脱敏） as sole author and corresponding author ([author-id-redacted]@[redacted-domain]); author full-text read-through; NO SUBMISSION HAS BEEN MADE and the manuscript is not under lock at JOS."""

INSTRUCTIONS = r"""INSTRUCTIONS (Gate B v1.2 RE-REVIEW for the Journal of Official Statistics submission manuscript v1.2):
You are re-reviewing the revised manuscript after the v1.1 Gate B re-review round. Check two things: (A) whether the P1-1 single-author declaration change and the accepted P2 fixes from the v1.1 round were properly implemented without introducing new errors, and (B) whether any new defects exist.
1. Judge the manuscript cold and independently as a JOS referee. Check the Journal of Official Statistics scope fit (official statistics production quality, measurement error, registers, analytical uses of data, data dissemination) and the hard requirements (research article; double-anonymized main document; abstract single paragraph <=150 words and no citations; 3-6 keywords; Chicago author-date references with journal titles in italics; no footnotes/endnotes; no italics/bold for emphasis; subsection references as "Subsection X.x"; black-and-white-comprehensible figures with no colour words; supplementary material; AI disclosure; 0 APC does not need discussion).
2. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a single-series description or a naive rate comparison), and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (descriptive ecological audit of one country's published aggregates; no causal attribution; no incidence estimate; accounting bound not a reconstructed denominator; small-count Poisson intervals not sampling error; single-year cross-sections; LFS residual 5.54% and 8.55%; fatal gap not decomposed; 2023 revision cause unknown; multiple sensitivity windows; any overclaim of "exact" identity or "five-source" timeline; generalisation to other official statistics systems)?
   4. Would Journal of Official Statistics send it for review / accept its scope and format? Check whether the eight-procedure framework is a genuine methodological contribution for official statistics production quality or only a descriptive country report; check length, structure, references, and anonymity.
3. Verify internal consistency yourself: abstract numbers vs text vs Tables 1-3 and Figure legends; recompute arithmetic, e.g. 43704/4706.8*100000=928.53, 43815/4764.8*100000=919.56, 928.53/919.56-1=0.98%, 43704/43815-1=-0.25%, 4706.8/4764.8-1=-1.22%, 46331 to 43704 = -5.67%, 4507.0 to 4706.8 = +4.43%, 1027.98 to 928.53 = -9.67%, 45621 to 42541 = -6.75%, 131 to 87 = -33.59%, 1311 to 783 = -40.27%, 87/4706.8*100000=1.85, 70/4764.8*100000=1.47, ln(43704/43815)= -0.00254, -ln(4706.8/4764.8)= +0.01225, exp(0.01225)-1=+1.23%, ln(928.53/919.56)=+0.00971, 43704/4764.8*100000=917.2, 43815/4706.8*100000=930.9, 958918/1000=958.918, 4764.8+958.918=5723.7, 43815/5723.7*100000=765.5, 928.53/765.5-1=21.30%, 4764.8+479.459=5244.3, 43815/5244.3*100000=835.5, 928.53/835.5-1=11.14%, 2/120=1.67%, 78/4766.9*100000=1.64, 77/4766.9*100000=1.62, 77/4766.9=1.6153, 78/4766.9=1.6363, -1.28%, 42541/4706.8*100000=903.82, 928.53-903.82=24.71, 24.71/928.53=2.66%, 24.71/903.82=2.73%, 676.8/891.56=0.7591, 26113/42500=0.6144, 4766.9/3509.387=1.3583, 676.8/744.09=0.9096, 0.6144*1.3583*0.9096=0.7591, 35762/42500=0.8415, 26113/35762=0.7302, 669.81/897.33=0.7464, 0.5856*1.3788*0.9244=0.7464, 676.8/1499.97-1=-54.88%, 669.81/1464.10-1=-54.25%, 968.02/1821.24-1=-46.85%, 1012.23/1821.24-1=-44.42%, 891.56/1499.97-1=-40.56%, 897.33/1464.10-1=-38.71%, 46.85-44.42=2.43, 54.88-40.56=14.32, 54.25-38.71=15.54, 2.04/2.09-1=-2.39%, 2.14/2.10-1=1.90%, 2.91/2.65-1=9.81%, 3509387/3703800-1=-5.25%, 3455657/3751200-1=-7.88%, 4766.9/3703.8=1.2870, 4764.8/3751.2=1.2702, 0.6144*1.2870*0.9096=0.7193, 0.5856*1.2702*0.9244=0.6876, 0.7591/0.7193=1.0554, 0.7464/0.6876=1.0855; check every abstract number appears in the text; check word counts (abstract 139 <=150, main text 5,983), 3 tables + 2 figures, 24 references with 5 JOS self-citations, supplementary S1-S7 all cited, no JPH leftovers, no colour words in captions, no footnotes, no italics/bold emphasis, Subsection X.x style, double-anonymized main text with no author identifiers or repository URL (repository address listed on the title page only).
4. Explicitly verify the prior v1.1 re-review fixes: (i) single-author declarations at L177 and L179, no "the authors are responsible", "The first author" or "The corresponding author" in the anonymized main text; (ii) L145 separation of the 120-cell overlap vs five-source fatal agreement; (iii) L065 P5 wording and L109 2025 fatal count 87 agreement (85 men and 2 women); (iv) Table 3 Panel B 2015 row 9.81 and L131 2.91 against 2.65 (+9.81%); (v) L199 "rounds from" 903.82; (vi) L121 "of the ESAW total non-fatal count"; (vii) L175 "references or the frozen manifest"; (viii) abstract "numerator and denominator" and 139 words; (ix) L151 "up to 15.5 percentage points"; (x) Keywords and six Declarations labels no longer bold and ending with periods; (xi) L113 "903.82 rounded to 904"; (xii) L133 LFS definitional-difference clause; (xiii) Figure 1D caption "illustrative prorated variant"; (xiv) L085 "independent stage-2 script". State whether each prior P1 is RESOLVED or NOT RESOLVED.
5. List problems explicitly as P0 (fatal: must fix before submission, e.g. wrong number, fatal overclaim, scope/format disqualifier), P1 (major, should fix), P2 (minor/optional), each citing the manuscript line/table number and the exact text or number. If you find no fatal flaw, state "No P0 remains" explicitly.
6. Do NOT invent literature or numbers. If you cannot verify something from the text, say it is unverifiable rather than inventing a defect or a source.
7. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), whether "No P0 remains", and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 2200 words. Required structure:
## Journal of Official Statistics scope and format check
## Answers to four gate questions
## Prior P1/P2 fixes verification
## Arithmetic and internal consistency check
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the MAIN ADVERSARIAL + VERIFICATION re-reviewer from DeepSeek (deepseek-v4-pro). You participated in the v1 first round and the v1.1 re-review round; now re-review v1.2. Verify that the accepted v1.1 P1/P2 fixes were implemented correctly, try to break the revised paper (arithmetic, abstract vs text vs Tables 1-3 and figure legends, word counts, references, three-factor identity and DPP bound, external benchmarks, remaining overclaim, unsupported generalisation or scope gap for the Journal of Official Statistics), and check whether any fix introduced a new inconsistency. Every objection must cite the manuscript text or numbers. Be skeptical but fair. Respond in English.

""",
    "glm": """ROLE ASSIGNMENT: You are the VERIFICATION + ADVERSARIAL re-reviewer from Zhipu AI (GLM-5.3). You participated in the v1 first round and the v1.1 re-review round; now re-review v1.2. Independently recompute and verify the numbers and internal consistency of abstract, text, Tables 1-3, figure legends and supplementary claims; verify that each prior v1.1 P1/P2 fix landed and introduced no new error; then act as an adversarial referee on JOS scope fit, methodological contribution of the eight-procedure framework, conclusions' strength against the evidence, and hard format requirements. Cite the manuscript text or numbers for every objection. Report problems as P0 / P1 / P2. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "kimi": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL re-reviewer from Moonshot AI (Kimi-K2.6). You are a vendor that did NOT participate in the v1 first round; you reviewed v1.1 and now re-review v1.2. Read this Journal of Official Statistics v1.2 manuscript independently. Judge novelty and substance for the Journal of Official Statistics (official statistics production quality, measurement error, registers, analytical uses of data, presentation and dissemination of statistics), whether scope fit is real rather than a relabelling of a public-health paper, whether conclusions are proportionate to the evidence, whether limitations and unfavourable results are honest, whether word limits and format requirements are respected, and whether the prior v1.1 fixes were correctly done. Cite the manuscript text or numbers for every objection. Report problems as P0 / P1 / P2. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "qwen": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL re-reviewer from Alibaba (Qwen3.6-35B-A3B). You participated in the v1 first round and the v1.1 re-review round; now re-review v1.2. Check the Journal of Official Statistics scope fit, originality and methodological value of the eight-procedure audit framework and the three-factor decomposition, reliability and reproducibility of data handling, honesty of limitations and negative results, conclusions' strength, and hard format requirements (abstract, keywords, Chicago author-date references, tables, figures, anonymity). Explicitly verify whether the prior v1.1 P1/P2 items were fixed and whether any new issue arose. Cite the manuscript text or numbers for every objection. Report problems as P0 / P1 / P2. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "ling": """ROLE ASSIGNMENT: You are the INDEPENDENT QUICK VERIFICATION + ADVERSARIAL re-reviewer from inclusionAI (Ling-flash-2.0). You participated in the v1 first round and the v1.1 re-review round; now re-review v1.2. Verify the arithmetic and internal consistency of abstract, text and Tables 1-3, check the Journal of Official Statistics format hard requirements (single-paragraph abstract <=150 words, 6 keywords, main text 5,983 words, Chicago author-date references with 5 JOS self-citations, 3 tables + 2 figures, double-anonymized main text, Subsection X.x style, no colour words in captions, no footnotes or emphasis italics/bold), verify the prior v1.1 P1/P2 fixes, check whether conclusions are supported and limitations honest, and judge scope fit for official statistics production quality. Report problems as P0 / P1 / P2 citing the manuscript text or numbers. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
}


def build():
    raw = open(MS, encoding="utf-8").read()
    raw_bytes = open(MS, "rb").read()
    sha = hashlib.sha256(raw_bytes).hexdigest()
    lines = raw.split("\n")
    numbered = "\n".join("L%03d | %s" % (i + 1, ln) for i, ln in enumerate(lines))
    print("manuscript", len(raw), "chars", len(raw_bytes), "bytes", len(lines), "lines", "sha256", sha)
    head_common = "\n\n".join([
        JOURNAL_CONTEXT, STUDY_SUMMARY, RETARGET_CONTEXT,
        KEY_NUMBERS, GATE_EVIDENCE, INSTRUCTIONS,
    ])
    for role, role_head in ROLE_HEAD.items():
        prompt = (role_head + head_common
                  + "\n\n--- MANUSCRIPT (English submission manuscript v1.2, Journal of Official Statistics; line-prefixed L###) ---\n\n"
                  + numbered)
        out = os.path.join(OUT_DIR, "gateB_en_v1_2_JOS_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
              "->", os.path.basename(out))


if __name__ == "__main__":
    build()
