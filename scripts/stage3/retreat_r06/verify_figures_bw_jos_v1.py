# -*- coding: utf-8 -*-
"""Independent verification of the R-06 JOS v1 black-and-white 600-dpi figures."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageChops

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
S2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
FIG = S3 / "figures_JOS_v1_bw"
OLD = S3 / "figures"

checks: list[dict] = []


def chk(cid: str, desc: str, ok: bool, detail: object = "") -> None:
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read_rows(p: Path) -> list[dict[str, str]]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


manifest = json.loads((FIG / "figure_sources_jos_v1_bw.json").read_text(encoding="utf-8"))
res = json.loads((S2 / "stage2_cz_results.json").read_text(encoding="utf-8"))

expected = {
    "Figure1": ("Figure1_Czech_rates_denominator_decomposition_bw", 4016, 6360, "Figure1_source.csv", 52),
    "Figure2": ("Figure2_Czech_ESAW_gap_factors_bw", 4016, 5520, "Figure2_source.csv", 70),
}

for label, (stem, width, height, src_name, nrows) in expected.items():
    entry = manifest["figures"][label]
    png = FIG / f"{stem}.png"
    tif = FIG / f"{stem}.tif"
    chk(f"{label}_exists", f"{label} PNG and TIFF exist", png.exists() and tif.exists())
    chk(f"{label}_manifest_png", f"{label} manifest PNG hash and bytes",
        entry["png"]["sha256"] == sha(png) and entry["png"]["bytes"] == png.stat().st_size)
    chk(f"{label}_manifest_tif", f"{label} manifest TIFF hash and bytes",
        entry["tif"]["sha256"] == sha(tif) and entry["tif"]["bytes"] == tif.stat().st_size)
    im_png = Image.open(png)
    im_tif = Image.open(tif)
    chk(f"{label}_dims", f"{label} dimensions {width}x{height}",
        im_png.size == (width, height) and im_tif.size == (width, height), (im_png.size, im_tif.size))
    chk(f"{label}_mode_L", f"{label} PNG and TIFF are single-channel greyscale (mode L)",
        im_png.mode == "L" and im_tif.mode == "L", (im_png.mode, im_tif.mode))
    dpi_png = tuple(round(float(x), 3) for x in im_png.info.get("dpi", (0, 0)))
    dpi_tif = tuple(round(float(x), 3) for x in im_tif.info.get("dpi", (0, 0)))
    chk(f"{label}_dpi", f"{label} 600 dpi", all(abs(x - 600) < 0.01 for x in dpi_png + dpi_tif), (dpi_png, dpi_tif))
    comp = im_tif.tag_v2.get(259)
    chk(f"{label}_lzw", f"{label} TIFF LZW compression", comp == 5, comp)
    diff = ImageChops.difference(im_png, im_tif)
    chk(f"{label}_pixels_equal", f"{label} PNG and TIFF pixels identical", diff.getbbox() is None)
    # greyscale content checks
    rgb = im_png.convert("RGB")
    r, g, b = rgb.split()
    chk(f"{label}_rgb_equal", f"{label} R=G=B on every pixel",
        ImageChops.difference(r, g).getbbox() is None and ImageChops.difference(r, b).getbbox() is None)
    hist = im_png.histogram()
    n_pix = sum(hist)
    n_levels = sum(1 for h in hist if h > 0)
    n_dark = sum(hist[:40])
    n_light = sum(hist[240:])
    n_mid = sum(hist[100:200])
    chk(f"{label}_levels", f"{label} more than 32 distinct grey levels", n_levels > 32, n_levels)
    chk(f"{label}_dark_ink", f"{label} has dark ink (>=0.5% pixels below 40)", 0.005 * n_pix < n_dark, n_dark)
    chk(f"{label}_light_ground", f"{label} has white paper ground (>=50% pixels above 240)",
        0.5 * n_pix < n_light, n_light)
    chk(f"{label}_mid_grey_pattern", f"{label} has mid-grey pattern/fill pixels (>=1% pixels 100-200)",
        0.01 * n_pix < n_mid, n_mid)
    src = FIG / src_name
    data = read_rows(src)
    chk(f"{label}_source_exists", f"{label} source CSV exists", src.exists())
    chk(f"{label}_source_rows", f"{label} source CSV rows {nrows}", len(data) == nrows, len(data))
    chk(f"{label}_source_hash", f"{label} source CSV hash",
        entry["source_csv_sha256"] == sha(src) and entry["source_csv_bytes"] == src.stat().st_size)
    old_src = OLD / src_name
    chk(f"{label}_source_identical_old", f"{label} source CSV byte-identical to the earlier colour figure source",
        old_src.exists() and sha(old_src) == sha(src))

# Source panel hashes against Stage 2 frozen files
for name, info in manifest["source_panels"].items():
    chk("PANEL_" + name, f"source file hash {name}",
        info["sha256"] == sha(S2 / name) and info["bytes"] == (S2 / name).stat().st_size)

# Source CSV values (same ground truth as the earlier colour figure verification)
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
chk("F1_52_rows", "Figure 1 source has 52 rows = 22 A + 11 B + 10 C + 9 D",
    sum(1 for r in d1 if r["panel"] == "A") == 22 and sum(1 for r in d1 if r["panel"] == "B") == 11
    and sum(1 for r in d1 if r["panel"] == "C") == 10 and sum(1 for r in d1 if r["panel"] == "D") == 9)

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
chk("F2_70_rows", "Figure 2 source has 70 rows = 30 A + 10 B + 30 C",
    sum(1 for r in d2 if r["panel"] == "A") == 30 and sum(1 for r in d2 if r["panel"] == "B") == 10
    and sum(1 for r in d2 if r["panel"] == "C") == 30)

# Cross-check figure sources against frozen panels
for y in range(2015, 2026):
    chk(f"CROSS_A_{y}", f"Figure 1A rate {y} matches main panel",
        vals1[("A", str(y), "rate_all_per100k")] == f'{float(next(r for r in read_rows(S2 / "cz_main_panel_2015_2025.csv") if r["year"] == str(y))["rate_all_per100k"])}')
for y in range(2015, 2025):
    chk(f"CROSS_ESAW_{y}", f"Figure 2A ESAW {y} matches ESAW panel",
        vals2[("A", str(y), "esaw_sinc_rate")] == f'{float(next(r for r in read_rows(S2 / "cz_esaw_comparison_2015_2024.csv") if r["year"] == str(y))["esaw_dge4_sinc"])}')

# Grayscale guarantee in the generator script: every hex colour has R=G=B
script = (HERE / "make_figures_bw_jos_v1.py").read_text(encoding="utf-8")
hexes = re.findall(r'"(#[0-9A-Fa-f]{6})"', script)
chk("SCRIPT_hex_present", "generator defines at least 5 greyscale hex colours", len(hexes) >= 5, len(hexes))
non_grey = [h for h in set(hexes) if not (h[1:3].lower() == h[3:5].lower() == h[5:7].lower())]
chk("SCRIPT_all_hex_grey", "every hex colour in the generator has R=G=B", not non_grey, sorted(set(hexes)))
has_hatch = all(x in script for x in ['"///"', '"..."'])
chk("SCRIPT_hatch_patterns", "generator uses distinct hatch patterns /// and ...", has_hatch)
chk("SCRIPT_dashed_lines", "generator uses dashed line styles (0, (4, 2))", "(0, (4, 2))" in script)
chk("SCRIPT_manifest_hash", "manifest script hash matches", manifest["generated_script_sha256"] == sha(HERE / "make_figures_bw_jos_v1.py"))

# Captions
text = (FIG / "figure_captions.md").read_text(encoding="utf-8")
chk("CAP_two", "two figure captions present",
    "**Figure 1." in text and "**Figure 2." in text and "**Figure 3." not in text)
colour_words = re.findall(r"\b(blue|green|red|orange|purple|pink|yellow|brown|cyan|magenta|colour|color|grey|gray)\b", text, re.I)
chk("CAP_no_colour_words", "captions contain no colour words (JOS 6.2)", not colour_words, colour_words)
for token in ["1,027.98", "1,036.44", "881.76", "919.56", "928.53", "4,507.0", "4,766.9", "4,764.8", "4,706.8",
              "-1.22%", "-0.00254", "+0.01225", "+0.00971", "917.2", "930.9", "958,918", "5,723.7", "+20.13%",
              "765.5", "+21.30%", "-4.37%", "-25.36%", "0.6144", "0.5856", "1.3583", "1.3788", "0.9096", "0.9244",
              "0.7591", "0.7464", "25.93%", "45.58%", "17.53%"]:
    chk("CAP_" + token, f"caption token {token}", token in text)
chk("CAP_script", "caption file derived from manuscript v1 legends",
    "**Figure 1. Czech work accident rates" in text and "**Figure 2. Czech national rates" in text)
chk("CAP_no_placeholder", "caption has no TODO or TBD",
    "TODO" not in text and "TBD" not in text and "to be" not in text.lower())
chk("CAP_no_chinese", "caption has no Chinese characters",
    re.search(r"[\u4e00-\u9fff]", text) is None)
chk("CAP_manuscript_hash", "manifest records v1 manuscript hash and it matches current file",
    manifest["manuscript_sha256"] == sha(S3 / "Manuscript_en_v1_JOS.md") ==
    "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6")
chk("CAP_manifest_hash", "manifest captures caption hash", manifest["captions_sha256"] == sha(FIG / "figure_captions.md"))

# Old colour figures untouched
for name, old_sha in [
    ("Figure1_Czech_rates_denominator_decomposition.png", "d140d47266befe290fc9266ebc6177ffe6959ee87dc73ad2de6a794f879b73ab"),
    ("Figure2_Czech_ESAW_gap_factors.png", "5c2f7be556df8e6d61bfeea5c4e0111207ed2bb54e60f6d380547f16043ad0ea"),
]:
    chk("OLD_UNCHANGED_" + name[:8], f"earlier colour figure {name} unchanged",
        sha(OLD / name) == old_sha, sha(OLD / name))

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "checks_passed": npass,
    "checks_failed": nfail,
    "all_pass": nfail == 0,
    "checks": checks,
}
(HERE / "verify_figures_bw_jos_v1_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"checks={len(checks)} passed={npass} failed={nfail} all_pass={nfail == 0}")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
