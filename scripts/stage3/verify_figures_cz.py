# -*- coding: utf-8 -*-
"""Independent verification of the round-027 Czech stage 3 figures."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
FIG = S3 / "figures"

checks: list[dict] = []


def chk(cid: str, desc: str, ok: bool, detail: object = "") -> None:
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read_rows(p: Path) -> list[dict[str, str]]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


manifest = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
res = json.loads((S2 / "stage2_cz_results.json").read_text(encoding="utf-8"))
main = read_rows(S2 / "cz_main_panel_2015_2025.csv")
es = read_rows(S2 / "cz_esaw_comparison_2015_2024.csv")
P = {int(r["year"]): r for r in main}
E = {int(r["year"]): r for r in es}

expected = {
    "Figure1": ("Figure1_Czech_rates_denominator_decomposition", 4016, 6360, "Figure1_source.csv", 52),
    "Figure2": ("Figure2_Czech_ESAW_gap_factors", 4016, 5520, "Figure2_source.csv", 70),
}

for label, (stem, width, height, src_name, nrows) in expected.items():
    entry = manifest["figures"][label]
    png = FIG / f"{stem}.png"
    tif = FIG / f"{stem}.tif"
    chk(f"{label}_exists", f"{label} PNG and TIFF exist", png.exists() and tif.exists())
    chk(f"{label}_manifest_png", f"{label} manifest PNG hash and bytes", entry["png"]["sha256"] == sha(png) and entry["png"]["bytes"] == png.stat().st_size)
    chk(f"{label}_manifest_tif", f"{label} manifest TIFF hash and bytes", entry["tif"]["sha256"] == sha(tif) and entry["tif"]["bytes"] == tif.stat().st_size)
    im_png = Image.open(png)
    im_tif = Image.open(tif)
    chk(f"{label}_dims", f"{label} dimensions {width}x{height}", im_png.size == (width, height) and im_tif.size == (width, height), (im_png.size, im_tif.size))
    chk(f"{label}_mode", f"{label} mode RGB", im_png.mode == "RGB" and im_tif.mode == "RGB", (im_png.mode, im_tif.mode))
    dpi_png = tuple(round(float(x), 3) for x in im_png.info.get("dpi", (0, 0)))
    dpi_tif = tuple(round(float(x), 3) for x in im_tif.info.get("dpi", (0, 0)))
    chk(f"{label}_dpi", f"{label} 600 dpi", all(abs(x - 600) < 0.01 for x in dpi_png + dpi_tif), (dpi_png, dpi_tif))
    comp = im_tif.tag_v2.get(259)
    chk(f"{label}_lzw", f"{label} TIFF LZW compression", comp == 5, comp)
    diff = ImageChops.difference(im_png.convert("RGB"), im_tif.convert("RGB"))
    chk(f"{label}_pixels_equal", f"{label} PNG and TIFF pixels identical", diff.getbbox() is None)
    src = FIG / src_name
    data = read_rows(src)
    chk(f"{label}_source_exists", f"{label} source CSV exists", src.exists())
    chk(f"{label}_source_rows", f"{label} source CSV rows {nrows}", len(data) == nrows, len(data))
    chk(f"{label}_source_hash", f"{label} source CSV hash", entry["source_csv_sha256"] == sha(src) and entry["source_csv_bytes"] == src.stat().st_size)

# Source panel hashes against Stage 2 frozen files
for name, info in manifest["source_panels"].items():
    chk("PANEL_" + name, f"source file hash {name}", info["sha256"] == sha(S2 / name) and info["bytes"] == (S2 / name).stat().st_size)

# Figure 1 source values
d1 = read_rows(FIG / "Figure1_source.csv")
vals1 = {(r["panel"], r["year_or_period"], r["series"]): r["value"] for r in d1}
for key, val in [
    (("A", "2015", "rate_all_per100k"), "1027.98"),
    (("A", "2016", "rate_all_per100k"), "1036.44"),
    (("A", "2020", "rate_all_per100k"), "881.76"),
    (("A", "2024", "rate_all_per100k"), "919.56"),
    (("A", "2025", "rate_all_per100k"), "928.53"),
    (("A", "2015", "rate_gt3_per100k"), "1012.23"),
    (("A", "2025", "rate_gt3_per100k"), "903.82"),
    (("B", "2015", "insured_total_k"), "4507.0"),
    (("B", "2024", "insured_total_k"), "4764.8"),
    (("B", "2025", "insured_total_k"), "4706.8"),
    (("C", "2024-2025", "log_accident_effect"), "-0.00254"),
    (("C", "2024-2025", "log_insured_effect"), "0.01225"),
    (("C", "2024-2025", "log_net_effect"), "0.00971"),
    (("C", "2025", "counterfactual_rate_insured_2024"), "917.2"),
    (("C", "2025", "counterfactual_rate_accidents_2024"), "930.9"),
    (("D", "2024", "insured_2024_published_k"), "4764.8"),
    (("D", "2024", "insured_2024_if_dpp_included_k"), "5723.7"),
    (("D", "2024", "dpp_inflation_pct"), "20.13"),
    (("D", "2024", "rate_2024_published"), "919.56"),
    (("D", "2024", "rate_2024_if_dpp_included"), "765.5"),
    (("D", "2025", "rate_2025_published"), "928.53"),
    (("D", "2024-2025", "rate_change_published_pct"), "0.98"),
    (("D", "2024-2025", "rate_change_if_dpp_included_pct"), "21.3"),
]:
    chk(f"F1_{key}", f"Figure 1 value {key}", vals1.get(key) == val, vals1.get(key))
chk("F1_32_unique_series", "Figure 1 has 52 rows = 22 A + 11 B + 10 C + 9 D",
    sum(1 for r in d1 if r["panel"] == "A") == 22 and sum(1 for r in d1 if r["panel"] == "B") == 11
    and sum(1 for r in d1 if r["panel"] == "C") == 10 and sum(1 for r in d1 if r["panel"] == "D") == 9)
chk("F1_covid_flags", "Figure 1 flags 2020 and 2021 as covid", all(r["flag"] == "covid" for r in d1 if r["panel"] == "A" and r["year_or_period"] in ("2020", "2021")))

# Figure 2 source values
d2 = read_rows(FIG / "Figure2_source.csv")
vals2 = {(r["panel"], r["year_or_period"], r["series"]): r["value"] for r in d2}
for key, val in [
    (("A", "2015", "domestic_gt3_rate"), "1012.23"),
    (("A", "2015", "esaw_sinc_rate"), "968.02"),
    (("A", "2024", "domestic_gt3_rate"), "897.33"),
    (("A", "2024", "esaw_sinc_rate"), "669.81"),
    (("A", "2024", "ratio_esaw_to_gt3"), "0.7464"),
    (("B", "2023", "num_factor"), "0.6144"),
    (("B", "2023", "den_factor"), "1.3583"),
    (("B", "2023", "std_factor"), "0.9096"),
    (("B", "2023", "ratio_product"), "0.7591"),
    (("B", "2024", "num_factor"), "0.5856"),
    (("B", "2024", "den_factor"), "1.3788"),
    (("B", "2024", "std_factor"), "0.9244"),
    (("B", "2024", "ratio_product"), "0.7464"),
    (("B", "2023", "gap_pct_vs_gt3"), "-24.09"),
    (("B", "2024", "gap_pct_vs_gt3"), "-25.36"),
    (("C", "2023", "domestic_fatal_rate"), "1.62"),
    (("C", "2023", "esaw_fatal_sinc"), "2.04"),
    (("C", "2023", "fatal_gap_pct"), "25.93"),
    (("C", "2024", "domestic_fatal_rate"), "1.47"),
    (("C", "2024", "esaw_fatal_sinc"), "2.14"),
    (("C", "2024", "fatal_gap_pct"), "45.58"),
    (("C", "2015", "domestic_fatal_rate"), "2.91"),
    (("C", "2015", "esaw_fatal_sinc"), "3.42"),
    (("C", "2015", "fatal_gap_pct"), "17.53"),
]:
    chk(f"F2_{key}", f"Figure 2 value {key}", vals2.get(key) == val, vals2.get(key))
chk("F2_row_split", "Figure 2 has 70 rows = 30 A + 10 B + 30 C",
    sum(1 for r in d2 if r["panel"] == "A") == 30 and sum(1 for r in d2 if r["panel"] == "B") == 10
    and sum(1 for r in d2 if r["panel"] == "C") == 30)

# Cross-check figure sources against frozen panels
for y in range(2015, 2026):
    chk(f"CROSS_A_{y}", f"Figure 1A rate {y} matches main panel",
        vals1[("A", str(y), "rate_all_per100k")] == f'{float(P[y]["rate_all_per100k"])}')
for y in range(2015, 2025):
    chk(f"CROSS_ESAW_{y}", f"Figure 2A ESAW {y} matches ESAW panel",
        vals2[("A", str(y), "esaw_sinc_rate")] == f'{float(E[y]["esaw_dge4_sinc"])}')

# Factor identity exact
e23, e24 = res["esaw"]["eyebrow_2023"], res["esaw"]["esaw_gap_2024"]
chk("ID_2023", "2023 factors multiply to ratio 0.7591",
    abs(round(e23["num_factor_acn_over_domestic"] * e23["den_factor_insured_over_esaw_employed"] * e23["std_factor"], 4) - 0.7591) < 1e-9)
chk("ID_2024", "2024 factors multiply to ratio 0.7464",
    abs(round(e24["num_factor_acn_over_domestic"] * e24["den_factor_insured_over_esaw_employed"] * e24["std_factor"], 4) - 0.7464) < 1e-9)
chk("ID_DPP", "DPP inflation 5723.7/4764.8 = +20.13%", abs((5723.7 / 4764.8 - 1) * 100 - 20.13) < 0.02)
chk("ID_DPP_RATE", "rate 43815/5723.7*100 = 765.5", abs(round(43815 / 5723.7 * 100, 1) - 765.5) < 1e-9)

# Captions and manifest
text = (FIG / "figure_captions.md").read_text(encoding="utf-8")
chk("CAP_two", "two figure captions present", all(f"**Figure {i}." in text for i in (1, 2)) and "**Figure 3." not in text)
for token in ["1,027.98", "1,036.44", "881.76", "919.56", "928.53", "4,507.0", "4,766.9", "4,764.8", "4,706.8",
              "-1.22%", "-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "958,918", "5,723.7", "+20.13%",
              "765.5", "+21.30%", "-4.37%", "-25.36%", "0.6144", "0.5856", "1.3583", "1.3788", "0.9096", "0.9244",
              "0.7591", "0.7464", "25.93%", "45.58%", "17.53%"]:
    chk("CAP_" + token, f"caption token {token}", token in text)
chk("CAP_script", "manifest script hash", manifest["generated_script_sha256"] == sha(HERE / "make_figures_cz.py"))
chk("CAP_caption_hash", "manifest caption hash", manifest["captions_sha256"] == sha(FIG / "figure_captions.md"))
chk("CAP_no_placeholder", "caption has no TODO or TBD", "TODO" not in text and "TBD" not in text and "to be" not in text.lower())

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "passed": npass,
    "failed": nfail,
    "all_pass": nfail == 0,
    "checks": checks,
}
(FIG / "verify_figures_cz_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"checks={len(checks)} passed={npass} failed={nfail} all_pass={nfail == 0}")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
