# R-06 external official benchmark (2026-12-30)

New Rule Manual Read (2026-12-30). Sources frozen 2026-12-30 from Eurostat dissemination API.

## Frozen sources

- `bench_esaw`: 5851 bytes, SHA-256 `6e2f9517110716cf78fe27674188d09632581c9f4caabdbab319e58b7697d503`
- `bench_lfs`: 5177 bytes, SHA-256 `0ae88dc41e7f73f47896fc52f5e4ac3a875c75a8263c5b3c74231d57018d80a7`
- `esaw_cz_cache`: 35222 bytes, SHA-256 `7f22b4ae2ecad97c5ded001d268c83e64080a672db20cd19f17f78e276e513be`
- `stage2_results`: 21303 bytes, SHA-256 `f7eecfbd4ef80c20a063a9c33ace128747021168edcf858aff508fadd06f4654`

## ESAW standardised incidence rate, non-fatal (D_GE4), per 100,000 employed persons (Eurostat hsw_mi01, NACE A-C-N, 2023 and 2024)

| Geo | 2015 | 2023 | 2024 |
|---|---:|---:|---:|
| EU27_2020 | 1821.24 | 1499.97 | 1464.1 |
| CZ | 968.02 | 676.8 | 669.81 |
| AT | 1761.87 | 1481.4 | 1456.66 |
| DE | 2100.73 | 1620.1 | 1582.32 |
| PL | 638.29 | 435.73 | 440.58 |
| SK | 532.11 | 424.82 | 449.79 |
| HU | 578.14 | 623.32 | 660.2 |

## ESAW standardised fatal incidence rate (FAT)

| Geo | 2015 | 2023 | 2024 |
|---|---:|---:|---:|
| EU27_2020 | 2.65 | 2.09 | 2.1 |
| CZ | 3.42 | 2.04 | 2.14 |
| AT | 4.17 | 2.53 | 2.3 |
| DE | 1.26 | 0.91 | 0.82 |
| PL | 2.66 | 1.28 | 2.17 |
| SK | 3.58 | 1.44 | 1.25 |
| HU | 2.85 | 1.86 | 2.38 |

## Czechia vs EU-27

- 2015_ratio: 0.5315
- 2015_gap_pct: -46.8483
- 2023_ratio: 0.4512
- 2023_gap_pct: -54.8791
- 2024_ratio: 0.4575
- 2024_gap_pct: -54.2511
- eu27_change_2015_2024_pct: -19.6097
- cz_esaw_change_2015_2024_pct: -30.8062
- 2023_nat_gt3_over_eu27_esaw: 0.5944
- 2023_native_gap_pct: -40.5615
- 2024_nat_gt3_over_eu27_esaw: 0.6129
- 2024_native_gap_pct: -38.7112
- 2023_understatement_pp: 14.3176
- 2024_understatement_pp: 15.5399
- 2015_ratio: 1.2906
- 2015_gap_pct: 29.0566
- 2023_ratio: 0.9761
- 2023_gap_pct: -2.3923
- 2024_ratio: 1.0190
- 2024_gap_pct: 1.9048
- eu27_fatal_change_2015_2024_pct: -20.7547
- cz_esaw_fatal_change_2015_2024_pct: -37.4269
- national_fatal_vs_eu27_esaw_2023_gap_pct: -22.4880
- national_fatal_vs_eu27_esaw_2024_gap_pct: -30.0000

## LFS employment denominator check (Eurostat lfsa_egan2, CZ, 2023-2024)

- 2023 lfs_acn_ths: 3703.8
- 2023 lfs_acn_persons: 3703800
- 2023 lfs_total_ths: 5042.0
- 2023 implied_esaw_employed: 3509387.3
- 2023 implied_over_lfs: 0.9475099357416706
- 2023 implied_shortfall_vs_lfs_pct: -5.2490064258329365
- 2023 den_factor_implied: 1.3583
- 2023 den_factor_lfs: 1.287029537232032
- 2023 partial_product_lfs: 0.7192670620055077
- 2023 partial_gap_lfs_pct: -28.073293799449228
- 2023 residual_ratio: 1.0553799000380018
- 2023 residual_pct_of_actual: 5.537990003800175
- 2024 lfs_acn_ths: 3751.2
- 2024 lfs_acn_persons: 3751200
- 2024 lfs_total_ths: 5171.0
- 2024 implied_esaw_employed: 3455657.1
- 2024 implied_over_lfs: 0.9212137715930901
- 2024 implied_shortfall_vs_lfs_pct: -7.878622840690985
- 2024 den_factor_implied: 1.3788
- 2024 den_factor_lfs: 1.2702068671358497
- 2024 partial_product_lfs: 0.6875993559053103
- 2024 partial_gap_lfs_pct: -31.24006440946897
- 2024 residual_ratio: 1.0855158510398417
- 2024 residual_pct_of_actual: 8.551585103984172

## Poisson-based intervals for national rates

- all_2024: {"count": 43815, "insured_k": 4764.8, "rate": 919.5559100067159, "ci_low": 910.9655739476189, "ci_high": 928.2070877483204, "count_ci": [43405.68766745614, 44227.21131703197]}
- all_2025: {"count": 43704, "insured_k": 4706.8, "rate": 928.5289368573129, "ci_low": 919.8437934575759, "ci_high": 937.2756717931625, "count_ci": [43295.20767046118, 44115.69131996057]}
- fatal_2024: {"count": 70, "insured_k": 4764.8, "rate": 1.46910678307589, "ci_low": 1.1452408098544637, "ci_high": 1.8561280396247262, "count_ci": [54.568434107945485, 88.44078883203895]}
- fatal_2025: {"count": 87, "insured_k": 4706.8, "rate": 1.8483895640350132, "ci_low": 1.4804842682038688, "ci_high": 2.279981698447434, "count_ci": [69.6834335358197, 107.31417858252382]}
- fatal_2023_revised: {"count": 77, "insured_k": 4766.9, "rate": 1.6153055444838367, "ci_low": 1.2747738751483462, "ci_high": 2.0188547798385303, "count_ci": [60.76719585444652, 96.2367885001229]}
- rate_ratio_all_2024_2025: {"ratio": 1.009758000305312, "ci_low": 0.9964666083252036, "ci_high": 1.0232266798124612}
- rate_ratio_all_change_pct_ci: [-0.3533391674796382, 2.322667981246118]
- fatal_count_ratio_2024_2025: {"ratio": 1.2428571428571429, "ci_low": 0.9073003754006813, "ci_high": 1.702516519811704}
- fatal_rate_ratio_2024_2025: {"ratio": 1.258172370673433, "ci_low": 0.9184806723695856, "ci_high": 1.723495944930485}
- revision_rate_2_of_120: {"point": 0.016666666666666666, "ci_low": 0.0020248223376930826, "ci_high": 0.05890921946702682, "ci_low_pct": 0.20248223376930827, "ci_high_pct": 5.890921946702682}

## Checks
26 assertions, 0 failed.
