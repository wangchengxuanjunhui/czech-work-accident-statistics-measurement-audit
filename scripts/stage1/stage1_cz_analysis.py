# -*- coding: utf-8 -*-
"""Stage 1 Czech supplementary decomposition analysis from stage1_cz_check.json + stage1_cz_revision_check.json."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段1-B-捷克工作事故统计测量审计"))

chk = json.load(open(os.path.join(OUT_DIR, "stage1_cz_check.json"), encoding="utf-8"))
ana = json.load(open(os.path.join(OUT_DIR, "stage1_cz_analysis.json"), encoding="utf-8"))
rev = json.load(open(os.path.join(OUT_DIR, "stage1_cz_revision_check.json"), encoding="utf-8"))
yr = {int(k): v for k, v in ana["yearly"].items()}
rate = {int(k): v for k, v in ana["rates"].items()}
ins = {605: None}

import re
import pymupdf

_doc = pymupdf.open(os.path.join(HERE, "_cache", "cz_2025_report.pdf"))
_pages = [_doc[i].get_text(sort=True) for i in range(_doc.page_count)]
insured = {}
for line in _pages[14].splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) >= 10 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
        try:
            insured[int(parts[0])] = float(parts[1].replace("\u00a0", "").replace(" ", "").replace(",", "."))
        except Exception:
            pass
assert sorted(insured) == list(range(2015, 2026)), insured

a24, a25 = yr[2024]["all"], yr[2025]["all"]
i24, i25 = insured[2024], insured[2025]
r24 = a24 / (i24 * 1000) * 100000
r25 = a25 / (i25 * 1000) * 100000
num_eff = math.log(a25 / a24)
den_eff = -math.log(i25 / i24)
net = math.log(r25 / r24)

out = {
    "rate_2024_recomputed": round(r24, 1),
    "rate_2025_recomputed": round(r25, 1),
    "rate_change_2024_2025_pct": round((r25 / r24 - 1) * 100, 2),
    "rate_change_2024_2025_log_decomp": {
        "numerator_effect_pct": round(num_eff * 100, 2),
        "denominator_effect_pct": round(den_eff * 100, 2),
        "net_pct": round(net * 100, 2),
    },
    "counterfactual_rate_2025_with_2024_insured": round(a25 / (i24 * 1000) * 100000, 1),
    "counterfactual_rate_2025_with_2024_accidents": round(a24 / (i25 * 1000) * 100000, 1),
    "insured_change_2024_2025_k": round(i25 - i24, 1),
    "insured_change_2024_2025_pct": round((i25 / i24 - 1) * 100, 2),
    "gt3_rate_2025": round(yr[2025]["gt3"] / (i25 * 1000) * 100000, 1),
    "gt3_rate_2024": round(yr[2024]["gt3"] / (i24 * 1000) * 100000, 1),
    "all_vs_gt3_rate_2025_diff_pct": round((yr[2025]["all"] / yr[2025]["gt3"] - 1) * 100, 2),
    "short_dpn_accidents_2025": yr[2025]["all"] - yr[2025]["gt3"],
    "short_dpn_accidents_2015": yr[2015]["all"] - yr[2015]["gt3"],
    "esaw_677_vs_domestic_928_5_ratio": round(677 / r25, 3),
    "esaw_gap_pct": round((677 / r25 - 1) * 100, 1),
    "fatal_2023_revision_2024report_to_2025report": {"2024_report": 78, "2025_report": 77,
                                                      "delta": -1,
                                                      "males": {"2024_report": 74, "2025_report": 73}},
    "n_revision_cells": rev["n_revision_cells"],
    "series_min_max": {
        "accidents": [min(yr[y]["all"] for y in yr), max(yr[y]["all"] for y in yr)],
        "fatal": [min(yr[y]["fatal"] for y in yr), max(yr[y]["fatal"] for y in yr)],
        "severe": [min(yr[y]["severe"] for y in yr), max(yr[y]["severe"] for y in yr)],
    },
}
with open(os.path.join(OUT_DIR, "stage1_cz_analysis2.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
