# -*- coding: utf-8 -*-
"""Build Supplementary_Tables_S1_S7_JOS_v1.md from the frozen v0.6 supplementary
tables plus the S7 external benchmark and uncertainty table."""
import json
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
R06 = BASE / "_src" / "round027_czech" / "stage3" / "retreat_r06"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
v06 = (S3 / "Supplementary_Tables_S1_S6_Czech_v06.md").read_text(encoding="utf-8")
bench = json.loads((R06 / "external_benchmark_r06.json").read_text(encoding="utf-8"))["benchmark"]

head_old = "# Supplementary Tables S1-S6: Czech work accident statistics measurement audit, 2015-2025\n\nManuscript: `Manuscript_draft_v0.6.md`."
head_new = "# Supplementary Tables S1-S7: Czech work accident statistics measurement audit, 2015-2025\n\nManuscript: `Manuscript_en_v1_JOS.md`."
assert head_old in v06
body = v06.replace(head_old, head_new)

nf = bench["non_fatal_standardised"]
fa = bench["fatal_standardised"]
lfs = bench["lfs_denominator_check"]
unc = bench["uncertainty"]

geos = [("EU27_2020", "EU-27"), ("CZ", "Czechia"), ("AT", "Austria"), ("DE", "Germany"),
        ("HU", "Hungary"), ("PL", "Poland"), ("SK", "Slovakia")]
lines = []
lines.append("\n## Table S7. External official benchmarks and uncertainty intervals (2026-12-30)\n")
lines.append("**Panel A. Eurostat ESAW standardised incidence rates per 100,000 (hsw_mi01, NACE A+C-N, total age and sex)**\n")
lines.append("| Country | Non-fatal 2015 | Non-fatal 2023 | Non-fatal 2024 | Fatal 2015 | Fatal 2023 | Fatal 2024 |")
lines.append("|---|---:|---:|---:|---:|---:|---:|")
for code, label in geos:
    lines.append(f"| {label} | {nf[code]['2015']:.2f} | {nf[code]['2023']:.2f} | {nf[code]['2024']:.2f} | {fa[code]['2015']:.2f} | {fa[code]['2023']:.2f} | {fa[code]['2024']:.2f} |")
lines.append("\n**Panel B. Czechia against the EU-27 and cross-measure comparison**\n")
lines.append("| Quantity | 2015 | 2023 | 2024 |")
lines.append("|---|---:|---:|---:|")
c = bench["cz_vs_eu27_nonfatal"]
n = bench["naive_cross_measure"]
f = bench["fatal_cz_vs_eu27"]
lines.append(f"| Czech ESAW non-fatal rate / EU-27 rate | {c['2015_ratio']:.4f} | {c['2023_ratio']:.4f} | {c['2024_ratio']:.4f} |")
lines.append(f"| Czech ESAW non-fatal gap vs EU-27 (%) | {c['2015_gap_pct']:.2f} | {c['2023_gap_pct']:.2f} | {c['2024_gap_pct']:.2f} |")
lines.append(f"| Czech national more-than-3-day rate vs EU-27 ESAW rate (%) | n/a | {n['2023_native_gap_pct']:.2f} | {n['2024_native_gap_pct']:.2f} |")
lines.append(f"| Cross-measure understatement of the gap (percentage points) | n/a | {n['2023_understatement_pp']:.2f} | {n['2024_understatement_pp']:.2f} |")
lines.append(f"| Czech ESAW fatal rate / EU-27 rate | {f['2015_ratio']:.4f} | {f['2023_ratio']:.4f} | {f['2024_ratio']:.4f} |")
lines.append(f"| Czech ESAW fatal gap vs EU-27 (%) | {f['2015_gap_pct']:.2f} | {f['2023_gap_pct']:.2f} | {f['2024_gap_pct']:.2f} |")
lines.append(f"| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | n/a | {f['national_fatal_vs_eu27_esaw_2023_gap_pct']:.2f} | {f['national_fatal_vs_eu27_esaw_2024_gap_pct']:.2f} |")
lines.append("\n**Panel C. Implied ESAW employed persons and Labour Force Survey employment, NACE A+C-N, Czechia**\n")
lines.append("| Quantity | 2023 | 2024 |")
lines.append("|---|---:|---:|")
lines.append(f"| Implied ESAW employed persons | {round(lfs['2023']['implied_esaw_employed']):,} | {round(lfs['2024']['implied_esaw_employed']):,} |")
lines.append(f"| LFS employment in A+C-N (000) | {lfs['2023']['lfs_acn_ths']:,.1f} | {lfs['2024']['lfs_acn_ths']:,.1f} |")
lines.append(f"| LFS total employment (000) | {lfs['2023']['lfs_total_ths']:,.1f} | {lfs['2024']['lfs_total_ths']:,.1f} |")
lines.append(f"| Implied ESAW denominator / LFS employment | {lfs['2023']['implied_over_lfs']:.4f} | {lfs['2024']['implied_over_lfs']:.4f} |")
lines.append(f"| Implied ESAW shortfall vs LFS (%) | {lfs['2023']['implied_shortfall_vs_lfs_pct']:.2f} | {lfs['2024']['implied_shortfall_vs_lfs_pct']:.2f} |")
lines.append(f"| Denominator-scope factor, implied ESAW denominator | {lfs['2023']['den_factor_implied']:.4f} | {lfs['2024']['den_factor_implied']:.4f} |")
lines.append(f"| Denominator-scope factor, LFS employment | {lfs['2023']['den_factor_lfs']:.4f} | {lfs['2024']['den_factor_lfs']:.4f} |")
lines.append(f"| Partial product with LFS denominator | {lfs['2023']['partial_product_lfs']:.4f} | {lfs['2024']['partial_product_lfs']:.4f} |")
lines.append(f"| Partial gap with LFS denominator (%) | {lfs['2023']['partial_gap_lfs_pct']:.2f} | {lfs['2024']['partial_gap_lfs_pct']:.2f} |")
lines.append(f"| Residual factor (actual ratio / partial product) | {lfs['2023']['residual_ratio']:.4f} | {lfs['2024']['residual_ratio']:.4f} |")
lines.append("\n**Panel D. Poisson-based 95% intervals for the national series and the revision proportion**\n")
lines.append("| Quantity | Point | 95% interval |")
lines.append("|---|---:|---|")
lines.append(f"| All-accident rate 2024 (per 100,000) | {unc['all_2024']['rate']:.2f} | {unc['all_2024']['ci_low']:.2f}-{unc['all_2024']['ci_high']:.2f} |")
lines.append(f"| All-accident rate 2025 (per 100,000) | {unc['all_2025']['rate']:.2f} | {unc['all_2025']['ci_low']:.2f}-{unc['all_2025']['ci_high']:.2f} |")
lines.append(f"| All-accident rate ratio 2025/2024 | {unc['rate_ratio_all_2024_2025']['ratio']:.4f} | {unc['rate_ratio_all_2024_2025']['ci_low']:.4f}-{unc['rate_ratio_all_2024_2025']['ci_high']:.4f} |")
lines.append(f"| Fatal rate 2024 (per 100,000) | {unc['fatal_2024']['rate']:.2f} | {unc['fatal_2024']['ci_low']:.2f}-{unc['fatal_2024']['ci_high']:.2f} |")
lines.append(f"| Fatal rate 2025 (per 100,000) | {unc['fatal_2025']['rate']:.2f} | {unc['fatal_2025']['ci_low']:.2f}-{unc['fatal_2025']['ci_high']:.2f} |")
lines.append(f"| Fatal rate 2023 revised (per 100,000) | {unc['fatal_2023_revised']['rate']:.2f} | {unc['fatal_2023_revised']['ci_low']:.2f}-{unc['fatal_2023_revised']['ci_high']:.2f} |")
lines.append(f"| Fatal rate ratio 2025/2024 | {unc['fatal_rate_ratio_2024_2025']['ratio']:.4f} | {unc['fatal_rate_ratio_2024_2025']['ci_low']:.4f}-{unc['fatal_rate_ratio_2024_2025']['ci_high']:.4f} |")
lines.append(f"| Fatal count ratio 2025/2024 | {unc['fatal_count_ratio_2024_2025']['ratio']:.4f} | {unc['fatal_count_ratio_2024_2025']['ci_low']:.4f}-{unc['fatal_count_ratio_2024_2025']['ci_high']:.4f} |")
lines.append(f"| Revised cells / 120 | 2/120 (1.67%) | {unc['revision_rate_2_of_120']['ci_low_pct']:.2f}%-{unc['revision_rate_2_of_120']['ci_high_pct']:.2f}% |")
lines.append("\nNote: Eurostat hsw_mi01 (standardised incidence rate RT_SINC, NACE A+C-N, total age and sex, severity D_GE4 and FAT) and lfsa_egan2 (thousand persons, ages 15-74, total sex) were frozen on 30 December 2026 (SHA-256 in the external benchmark record). The national insured persons are 4,766,900 (2023) and 4,764,800 (2024). Poisson-based intervals treat annual counts as Poisson variables and denominators as fixed administrative totals; they describe small-count variability and are not sampling-error estimates. The revision proportion uses the exact Clopper-Pearson interval.\n")
out = body.rstrip() + "\n" + "\n".join(lines)
out_path = S3 / "Supplementary_Tables_S1_S7_JOS_v1.md"
out_path.write_text(out, encoding="utf-8")
print("written", out_path, len(out.encode("utf-8")))
