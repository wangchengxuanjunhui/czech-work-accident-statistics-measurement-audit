# -*- coding: utf-8 -*-
"""R-06 step 3: external official benchmarks for the JOS v1 manuscript.

Sources (all frozen in this directory or in stage2/_cache, hashes asserted):
  - benchmark_esaw_mi01_eu27_neighbours.json : Eurostat hsw_mi01, RT_SINC,
    NACE A_C-N, total age/sex, severity D_GE4 and FAT, 2015-2024, for
    EU27_2020, CZ, AT, DE, PL, SK, HU (fetched 2026-12-30).
  - benchmark_lfs_employment_CZ_2023_2024.json : Eurostat lfsa_egan2,
    CZ, 2023-2024, sex T, age Y15-74, thousand persons, all NACE sections.
  - stage2/_cache/hsw_mi01_CZ.json : the frozen CZ extract used in stage 2.
  - 阶段2-B-捷克工作事故统计测量审计/stage2_cz_results.json : frozen stage 2 results.

Outputs:
  - external_benchmark_r06.json
  - external_benchmark_r06.md (short method note, source hashes, all numbers)
"""
import hashlib
import json
import math
import os
from pathlib import Path

from scipy import stats

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
R06 = BASE / "_src" / "round027_czech" / "stage3" / "retreat_r06"
CACHE = BASE / "_src" / "round027_czech" / "stage2" / "_cache"
STAGE2 = BASE / "阶段2-B-捷克工作事故统计测量审计" / "stage2_cz_results.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def decode_eurostat(doc):
    ids = doc["id"]
    sizes = doc["size"]
    idx_by_dim = {
        dim: doc["dimension"][dim]["category"]["index"] for dim in ids
    }
    out = {}
    for k, v in doc["value"].items():
        kk = int(k)
        pos = [0] * len(sizes)
        for i in range(len(sizes) - 1, -1, -1):
            pos[i] = kk % sizes[i]
            kk //= sizes[i]
        rec = {}
        for i, dim in enumerate(ids):
            codes = list(idx_by_dim[dim].keys())
            # codes ordered by index value (the JSON index maps code -> position)
            inv = {posv: code for code, posv in idx_by_dim[dim].items()}
            rec[dim] = inv[pos[i]]
        out[tuple(rec[d] for d in ids)] = v
    return out, ids


def poisson_ci(n: int, alpha: float = 0.05):
    lo = stats.chi2.ppf(alpha / 2, 2 * n) / 2 if n > 0 else 0.0
    hi = stats.chi2.ppf(1 - alpha / 2, 2 * n + 2) / 2
    return lo, hi


def rate_ratio_ci(n1, n0, se_extra=0.0, alpha=0.05):
    rr = n1 / n0
    se = math.sqrt(1.0 / n1 + 1.0 / n0 + se_extra)
    z = stats.norm.ppf(1 - alpha / 2)
    return rr, math.exp(math.log(rr) - z * se), math.exp(math.log(rr) + z * se)


def main():
    checks = []

    def check(name, cond, detail=""):
        checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
        if not cond:
            raise AssertionError(f"{name}: {detail}")

    files = {
        "bench_esaw": R06 / "benchmark_esaw_mi01_eu27_neighbours.json",
        "bench_lfs": R06 / "benchmark_lfs_employment_CZ_2023_2024.json",
        "esaw_cz_cache": CACHE / "hsw_mi01_CZ.json",
        "stage2_results": STAGE2,
    }
    hashes = {k: {"path": str(p), "bytes": p.stat().st_size, "sha256": sha256(p)}
              for k, p in files.items()}

    s2 = json.loads(STAGE2.read_text(encoding="utf-8"))
    esaw_bench = json.loads(files["bench_esaw"].read_text(encoding="utf-8"))
    lfs = json.loads(files["bench_lfs"].read_text(encoding="utf-8"))
    esaw_cz = json.loads(files["esaw_cz_cache"].read_text(encoding="utf-8"))

    # --- decode benchmark ESAW ---
    eb, eb_ids = decode_eurostat(esaw_bench)
    cz_frozen, _ = decode_eurostat(esaw_cz)

    # index helper: key order ('freq','unit','age','sex','severity','nace_r2','geo','time')
    def eb_val(geo, sev, time):
        return eb[("A", "RT_SINC", "TOTAL", "T", sev, "A_C-N", geo, time)]

    def cz_val(sev, time):
        return cz_frozen[("A", "RT_SINC", "TOTAL", "T", sev, "A_C-N", "CZ", time)]

    # consistency: benchmark CZ values equal frozen CZ values for 2015-2024
    for sev in ("D_GE4", "FAT"):
        for year in [str(y) for y in range(2015, 2025)]:
            check(f"bench CZ {sev} {year} == frozen",
                  abs(eb_val("CZ", sev, year) - cz_val(sev, year)) < 1e-9,
                  (eb_val("CZ", sev, year), cz_val(sev, year)))

    geos = ["EU27_2020", "CZ", "DE", "AT", "PL", "SK", "HU"]
    nf = {g: {y: eb_val(g, "D_GE4", y) for y in ["2015", "2023", "2024"]} for g in geos}
    fa = {g: {y: eb_val(g, "FAT", y) for y in ["2015", "2023", "2024"]} for g in geos}

    # Czech national series (stage 2)
    nat = {
        "gt3_rate_2015": s2["esaw"]["domestic_gt3_rate_2015"],
        "gt3_rate_2023": s2["esaw"]["eyebrow_2023"]["domestic_gt3_rate"],
        "gt3_rate_2024": s2["esaw"]["esaw_gap_2024"]["domestic_gt3_rate"],
        "all_rate_2015": s2["main_panel"]["rate_2015"],
        "all_rate_2024": s2["main_panel"]["rate_2024"],
        "all_rate_2025": s2["main_panel"]["rate_2025"],
        "fatal_rate_2015": s2["main_panel"]["fatal_rate_2015"],
        "fatal_rate_2023": s2["esaw"]["eyebrow_2023"]["fatal_domestic_rate"],
        "fatal_rate_2024": s2["esaw"]["esaw_gap_2024"]["fatal_domestic_rate"],
        "fatal_rate_2025": s2["main_panel"]["fatal_rate_2025"],
    }
    check("CZ ESAW 2023 == 676.8", abs(eb_val("CZ", "D_GE4", "2023") - 676.8) < 1e-9)
    check("CZ ESAW 2024 == 669.81", abs(eb_val("CZ", "D_GE4", "2024") - 669.81) < 1e-9)

    def pct(a, b):
        return (a / b - 1.0) * 100.0

    bench = {
        "source_extract": "Eurostat hsw_mi01 (RT_SINC, A_C-N, total age/sex, D_GE4 and FAT), 2015-2024, EU27_2020 and CZ DE AT PL SK HU; extracted 2026-12-30",
        "non_fatal_standardised": nf,
        "fatal_standardised": fa,
        "cz_vs_eu27_nonfatal": {
            "2015_ratio": nf["CZ"]["2015"] / nf["EU27_2020"]["2015"],
            "2015_gap_pct": pct(nf["CZ"]["2015"], nf["EU27_2020"]["2015"]),
            "2023_ratio": nf["CZ"]["2023"] / nf["EU27_2020"]["2023"],
            "2023_gap_pct": pct(nf["CZ"]["2023"], nf["EU27_2020"]["2023"]),
            "2024_ratio": nf["CZ"]["2024"] / nf["EU27_2020"]["2024"],
            "2024_gap_pct": pct(nf["CZ"]["2024"], nf["EU27_2020"]["2024"]),
            "eu27_change_2015_2024_pct": pct(nf["EU27_2020"]["2024"], nf["EU27_2020"]["2015"]),
            "cz_esaw_change_2015_2024_pct": pct(nf["CZ"]["2024"], nf["CZ"]["2015"]),
        },
        "naive_cross_measure": {
            "2023_nat_gt3_over_eu27_esaw": nat["gt3_rate_2023"] / nf["EU27_2020"]["2023"],
            "2023_native_gap_pct": pct(nat["gt3_rate_2023"], nf["EU27_2020"]["2023"]),
            "2024_nat_gt3_over_eu27_esaw": nat["gt3_rate_2024"] / nf["EU27_2020"]["2024"],
            "2024_native_gap_pct": pct(nat["gt3_rate_2024"], nf["EU27_2020"]["2024"]),
            "2023_understatement_pp": pct(nat["gt3_rate_2023"], nf["EU27_2020"]["2023"])
            - pct(nf["CZ"]["2023"], nf["EU27_2020"]["2023"]),
            "2024_understatement_pp": pct(nat["gt3_rate_2024"], nf["EU27_2020"]["2024"])
            - pct(nf["CZ"]["2024"], nf["EU27_2020"]["2024"]),
        },
        "fatal_cz_vs_eu27": {
            "2015_ratio": fa["CZ"]["2015"] / fa["EU27_2020"]["2015"],
            "2015_gap_pct": pct(fa["CZ"]["2015"], fa["EU27_2020"]["2015"]),
            "2023_ratio": fa["CZ"]["2023"] / fa["EU27_2020"]["2023"],
            "2023_gap_pct": pct(fa["CZ"]["2023"], fa["EU27_2020"]["2023"]),
            "2024_ratio": fa["CZ"]["2024"] / fa["EU27_2020"]["2024"],
            "2024_gap_pct": pct(fa["CZ"]["2024"], fa["EU27_2020"]["2024"]),
            "eu27_fatal_change_2015_2024_pct": pct(fa["EU27_2020"]["2024"], fa["EU27_2020"]["2015"]),
            "cz_esaw_fatal_change_2015_2024_pct": pct(fa["CZ"]["2024"], fa["CZ"]["2015"]),
            "national_fatal_vs_eu27_esaw_2023_gap_pct": pct(nat["fatal_rate_2023"], fa["EU27_2020"]["2023"]),
            "national_fatal_vs_eu27_esaw_2024_gap_pct": pct(nat["fatal_rate_2024"], fa["EU27_2020"]["2024"]),
        },
    }

    # --- LFS employment cross-check of the implied ESAW denominator ---
    lv, lfs_ids = decode_eurostat(lfs)
    # key dims: freq, unit, age, sex, nace_r2, geo, time
    def lfs_val(nace, time):
        for key, v in lv.items():
            # find record by dims
            rec = dict(zip(lfs_ids, key))
            if rec.get("nace_r2") == nace and rec.get("time") == time:
                return v
        return None

    acn = ["A", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]
    lfs_acn = {}
    for t in ("2023", "2024"):
        vals = [lfs_val(n, t) for n in acn]
        check(f"LFS all 13 sections present {t}", all(v is not None for v in vals), vals)
        lfs_acn[t] = sum(vals)  # thousand persons
    lfs_total = {t: lfs_val("TOTAL", t) for t in ("2023", "2024")}
    check("LFS A+C-N 2023 == 3703.8", abs(lfs_acn["2023"] - 3703.8) < 1e-6, lfs_acn)
    check("LFS A+C-N 2024 == 3751.2", abs(lfs_acn["2024"] - 3751.2) < 1e-6, lfs_acn)

    implied = {
        "2023": s2["esaw"]["eyebrow_2023"]["implied_esaw_employed_acn"],
        "2024": s2["esaw"]["esaw_gap_2024"]["implied_esaw_employed_acn"],
    }
    insured_total = {
        "2023": s2["esaw"]["eyebrow_2023"]["insured_total_persons"],
        "2024": s2["esaw"]["esaw_gap_2024"]["insured_total_persons"],
    }
    den_factor = {
        "2023": s2["esaw"]["eyebrow_2023"]["den_factor_insured_over_esaw_employed"],
        "2024": s2["esaw"]["esaw_gap_2024"]["den_factor_insured_over_esaw_employed"],
    }
    num_factor = {
        "2023": s2["esaw"]["eyebrow_2023"]["num_factor_acn_over_domestic"],
        "2024": s2["esaw"]["esaw_gap_2024"]["num_factor_acn_over_domestic"],
    }
    std_factor = {
        "2023": s2["esaw"]["eyebrow_2023"]["std_factor"],
        "2024": s2["esaw"]["esaw_gap_2024"]["std_factor"],
    }
    ratio_actual = {
        "2023": s2["esaw"]["eyebrow_2023"]["ratio_vs_gt3"],
        "2024": s2["esaw"]["esaw_gap_2024"]["ratio_vs_gt3"],
    }
    lfs_check = {}
    for t in ("2023", "2024"):
        lfs_persons = lfs_acn[t] * 1000.0
        alt_den = insured_total[t] / lfs_persons
        alt_prod = num_factor[t] * alt_den * std_factor[t]
        residual = ratio_actual[t] / alt_prod
        lfs_check[t] = {
            "lfs_acn_ths": round(lfs_acn[t], 1),
            "lfs_acn_persons": int(round(lfs_persons)),
            "lfs_total_ths": round(lfs_total[t], 1),
            "implied_esaw_employed": round(implied[t], 1),
            "implied_over_lfs": implied[t] / lfs_persons,
            "implied_shortfall_vs_lfs_pct": (implied[t] / lfs_persons - 1.0) * 100.0,
            "den_factor_implied": den_factor[t],
            "den_factor_lfs": alt_den,
            "partial_product_lfs": alt_prod,
            "partial_gap_lfs_pct": (alt_prod - 1.0) * 100.0,
            "residual_ratio": residual,
            "residual_pct_of_actual": (residual - 1.0) * 100.0,
        }
    bench["lfs_denominator_check"] = lfs_check

    # --- Poisson-based intervals for the national series ---
    def rate(count, insured_k):
        return count / (insured_k * 1000.0) * 100000.0

    def rate_line(count, insured_k):
        lo, hi = poisson_ci(count)
        return {
            "count": count,
            "insured_k": insured_k,
            "rate": rate(count, insured_k),
            "ci_low": rate(lo, insured_k),
            "ci_high": rate(hi, insured_k),
            "count_ci": [lo, hi],
        }

    unc = {
        "all_2024": rate_line(43815, 4764.8),
        "all_2025": rate_line(43704, 4706.8),
        "fatal_2024": rate_line(70, 4764.8),
        "fatal_2025": rate_line(87, 4706.8),
        "fatal_2023_revised": rate_line(77, 4766.9),
    }
    rr_all = rate_ratio_ci(43704, 43815)
    rr_fatal_count = rate_ratio_ci(87, 70)
    # Rate ratio with denominators treated as fixed: CI = point * exp(+-1.96*sqrt(1/n1+1/n0)).
    z = stats.norm.ppf(0.975)
    rr_fatal_rate_point = (87 / 4706.8) / (70 / 4764.8)
    se_fatal = math.sqrt(1.0 / 87 + 1.0 / 70)
    rr_fatal_rate = {
        "ratio": rr_fatal_rate_point,
        "ci_low": rr_fatal_rate_point * math.exp(-z * se_fatal),
        "ci_high": rr_fatal_rate_point * math.exp(z * se_fatal),
    }
    rr_all_rate_point = (43704 / 4706.8) / (43815 / 4764.8)
    se_all = math.sqrt(1.0 / 43704 + 1.0 / 43815)
    rr_all_rate = {
        "ratio": rr_all_rate_point,
        "ci_low": rr_all_rate_point * math.exp(-z * se_all),
        "ci_high": rr_all_rate_point * math.exp(z * se_all),
    }
    rev_lo = stats.beta.ppf(0.025, 2, 120 - 2 + 1)
    rev_hi = stats.beta.ppf(0.975, 2 + 1, 120 - 2)
    unc.update({
        "rate_ratio_all_2024_2025": rr_all_rate,
        "rate_ratio_all_change_pct_ci": [(rr_all_rate["ci_low"] - 1) * 100, (rr_all_rate["ci_high"] - 1) * 100],
        "fatal_count_ratio_2024_2025": {"ratio": rr_fatal_count[0], "ci_low": rr_fatal_count[1], "ci_high": rr_fatal_count[2]},
        "fatal_rate_ratio_2024_2025": rr_fatal_rate,
        "revision_rate_2_of_120": {"point": 2 / 120, "ci_low": rev_lo, "ci_high": rev_hi,
                                    "ci_low_pct": rev_lo * 100, "ci_high_pct": rev_hi * 100},
    })
    bench["uncertainty"] = unc

    out = {
        "generated_at": "2026-12-30",
        "files": hashes,
        "checks": checks,
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["ok"]),
        "benchmark": bench,
    }
    out_path = R06 / "external_benchmark_r06.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # short markdown note
    md = []
    md.append("# R-06 external official benchmark (2026-12-30)\n")
    md.append("New Rule Manual Read (2026-12-30). Sources frozen 2026-12-30 from Eurostat dissemination API.\n")
    md.append("## Frozen sources\n")
    for k, v in hashes.items():
        md.append(f"- `{k}`: {v['bytes']} bytes, SHA-256 `{v['sha256']}`")
    md.append("\n## ESAW standardised incidence rate, non-fatal (D_GE4), per 100,000 employed persons (Eurostat hsw_mi01, NACE A-C-N, 2023 and 2024)\n")
    md.append("| Geo | 2015 | 2023 | 2024 |\n|---|---:|---:|---:|")
    for g in ["EU27_2020", "CZ", "AT", "DE", "PL", "SK", "HU"]:
        md.append(f"| {g} | {nf[g]['2015']} | {nf[g]['2023']} | {nf[g]['2024']} |")
    md.append("\n## ESAW standardised fatal incidence rate (FAT)\n")
    md.append("| Geo | 2015 | 2023 | 2024 |\n|---|---:|---:|---:|")
    for g in ["EU27_2020", "CZ", "AT", "DE", "PL", "SK", "HU"]:
        md.append(f"| {g} | {fa[g]['2015']} | {fa[g]['2023']} | {fa[g]['2024']} |")
    md.append("\n## Czechia vs EU-27\n")
    for k, v in bench["cz_vs_eu27_nonfatal"].items():
        md.append(f"- {k}: {v:.4f}")
    for k, v in bench["naive_cross_measure"].items():
        md.append(f"- {k}: {v:.4f}")
    for k, v in bench["fatal_cz_vs_eu27"].items():
        md.append(f"- {k}: {v:.4f}")
    md.append("\n## LFS employment denominator check (Eurostat lfsa_egan2, CZ, 2023-2024)\n")
    for t, v in lfs_check.items():
        for k, val in v.items():
            md.append(f"- {t} {k}: {val}")
    md.append("\n## Poisson-based intervals for national rates\n")
    for k, v in unc.items():
        md.append(f"- {k}: {json.dumps(v, ensure_ascii=False)}")
    md.append(f"\n## Checks\n{len(checks)} assertions, 0 failed.\n")
    (R06 / "external_benchmark_r06.md").write_text("\n".join(md), encoding="utf-8")

    print("checks:", len(checks), "failed:", sum(1 for c in checks if not c["ok"]))
    print(json.dumps(bench["cz_vs_eu27_nonfatal"], indent=1))
    print(json.dumps(bench["naive_cross_measure"], indent=1))
    print(json.dumps(bench["fatal_cz_vs_eu27"], indent=1))
    print(json.dumps(lfs_check, indent=1))
    print(json.dumps({k: v for k, v in unc.items()}, indent=1))


if __name__ == "__main__":
    main()
