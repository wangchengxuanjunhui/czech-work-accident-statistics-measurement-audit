# -*- coding: utf-8 -*-
"""Generate the two 600-dpi manuscript figures for the round-027 Czech
work accident statistics measurement audit (v0.5 revision: Figure 2 panel A
removes the duplicate 2020 label that crossed the legend; panel B value labels
get a white backing so they do not cross the y=1.0 reference line).

Inputs are the frozen Stage 2 panels and results JSON in
阶段2-B-捷克工作事故统计测量审计. Outputs go to
阶段3-B-捷克工作事故统计测量审计/figures/.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S2 = BASE / "阶段2-B-捷克工作事故统计测量审计"
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
FIG = S3 / "figures"
FIG.mkdir(parents=True, exist_ok=True)

W = 4016.0 / 600.0

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 8.0,
        "axes.titlesize": 8.8,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.2,
        "ytick.labelsize": 7.2,
        "legend.fontsize": 7.0,
        "axes.linewidth": 0.8,
        "savefig.dpi": 600,
        "figure.dpi": 600,
    }
)

C_RATE = "#0072B2"
C_GT3 = "#009E73"
C_INS = "#8A6E4B"
C_NUM = "#1F4E79"
C_DEN = "#D55E00"
C_STD = "#009E73"
C_RATIO = "#555555"
C_FATAL = "#7A3B2E"
C_DOMF = "#0072B2"
C_ESAW = "#CC79A7"
C_GRAY = "#777777"


def read_csv(name: str) -> list[dict[str, str]]:
    with open(S2 / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(fig: plt.Figure, stem: str) -> tuple[Path, Path]:
    png = FIG / f"{stem}.png"
    tif = FIG / f"{stem}.tif"
    tmp = FIG / f"_tmp_{stem}.png"
    fig.savefig(tmp, dpi=600, facecolor="white")
    im = Image.open(tmp).convert("RGB")
    im.save(png, dpi=(600, 600))
    im.save(tif, compression="tiff_lzw", dpi=(600, 600))
    tmp.unlink()
    return png, tif


def panel_label(ax: plt.Axes, letter: str, title: str) -> None:
    ax.set_title(f"{letter}  {title}", loc="left", fontweight="bold", pad=5)


def fmt_thousand(v: float) -> str:
    return f"{v:,.0f}"


main = read_csv("cz_main_panel_2015_2025.csv")
es = read_csv("cz_esaw_comparison_2015_2024.csv")
res = json.loads((S2 / "stage2_cz_results.json").read_text(encoding="utf-8"))

P = {int(r["year"]): r for r in main}
E = {int(r["year"]): r for r in es}
YEARS = list(range(2015, 2026))
EYEARS = list(range(2015, 2025))
assert sorted(P) == YEARS and sorted(E) == EYEARS

rate_all = [float(P[y]["rate_all_per100k"]) for y in YEARS]
rate_gt3 = [float(P[y]["rate_gt3_per100k"]) for y in YEARS]
insured = [float(P[y]["insured_total_k"]) for y in YEARS]
short_le3 = [int(P[y]["short_le3_all"]) for y in YEARS]
short_share = [float(P[y]["short_share_pct"]) for y in YEARS]

dec = res["decomp_2024_2025"]
dpp = res["dpp"]
esaw = res["esaw"]
e23 = esaw["eyebrow_2023"]
e24 = esaw["esaw_gap_2024"]

# assertions double-checking the frozen sources
assert (rate_all[0], round(rate_all[1], 2), round(rate_all[5], 2), round(rate_all[9], 2), round(rate_all[10], 2)) == (1027.98, 1036.44, 881.76, 919.56, 928.53)
assert (insured[0], insured[8], insured[9], insured[10]) == (4507.0, 4766.9, 4764.8, 4706.8)
assert abs(dec["log_num_effect"] + 0.00254) < 1e-9 and abs(dec["log_den_effect"] - 0.01225) < 1e-9
assert abs(dec["log_net"] - 0.00971) < 1e-9
assert dec["counterfactual_rate_2025_if_insured_2024"] == 917.2 and dec["counterfactual_rate_2025_if_accidents_2024"] == 930.9
assert dpp["raw_uncleaned_2024_denominator_k_approx"] == 5723.7 and dpp["rate_2024_if_uncleaned_denominator"] == 765.5
assert dpp["rate_2024_published"] == 919.56 and dpp["rate_change_2024_2025_if_2024_uncleaned_pct"] == 21.3
assert dpp["raw_inflation_pct"] == 20.13
assert e23["num_factor_acn_over_domestic"] == 0.6144 and e23["den_factor_insured_over_esaw_employed"] == 1.3583
assert e23["std_factor"] == 0.9096 and e23["identity_product"] == 0.7591
assert e24["num_factor_acn_over_domestic"] == 0.5856 and e24["den_factor_insured_over_esaw_employed"] == 1.3788
assert e24["std_factor"] == 0.9244 and e24["identity_product"] == 0.7464

# ================================================================== Figure 1
fig, axes = plt.subplots(4, 1, figsize=(W, 10.6))
fig.subplots_adjust(left=0.100, right=0.965, top=0.955, bottom=0.058, hspace=0.60)

# ---------------- Panel A: rate series
ax = axes[0]
ax.axvspan(2019.55, 2021.45, color="#EAF1F8", zorder=0)
ax.plot(YEARS, rate_all, color=C_RATE, lw=1.25, marker="o", ms=2.4, mfc="white", mew=0.6, zorder=4,
        label="All-accident rate")
ax.plot(YEARS, rate_gt3, color=C_GT3, lw=1.15, ls=(0, (4, 2)), marker="s", ms=2.1, mfc="white", mew=0.55,
        zorder=3, label="More-than-3-day rate")
ax.annotate("1,027.98\n(2015)", xy=(2015, 1027.98), xytext=(2014.8, 1002.0), fontsize=6.5, ha="left", va="top",
            color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("1,036.44 peak\n(2016)", xy=(2016, 1036.44), xytext=(2017.0, 1084.0), fontsize=6.5, ha="left",
            va="top", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("881.76 low\n(2020)", xy=(2020, 881.76), xytext=(2017.0, 872.0), fontsize=6.5, ha="left", va="center",
            color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("919.56\n(2024)", xy=(2024, 919.56), xytext=(2023.0, 878.0), fontsize=6.5, ha="left", va="center",
            color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("928.53\n(2025)", xy=(2025, 928.53), xytext=(2025.25, 980.0), fontsize=6.5, ha="left", va="center",
            color="#222222")
ax.set_xlim(2014.5, 2026.0)
ax.set_ylim(850, 1105)
ax.set_ylabel("Rate per 100,000\ninsured persons")
ax.set_xticks(YEARS)
ax.set_xticklabels([str(y) for y in YEARS])
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "A", "All-accident and more-than-3-day rate, 2015-2025")
ax.legend(loc="upper right", ncol=2, frameon=False, handlelength=1.7, columnspacing=1.0, bbox_to_anchor=(1.0, 0.99))

# ---------------- Panel B: insured persons
ax = axes[1]
cols = [C_INS if y < 2025 else "#C96A3B" for y in YEARS]
ax.bar(YEARS, insured, color=cols, width=0.62, edgecolor="white", zorder=3)
for y, v in zip(YEARS, insured):
    ax.text(y, v + 12, f"{v:,.0f}", ha="center", va="bottom", fontsize=5.9, color="#222222",
            rotation=90)
ax.text(2014.65, 6200.0, "2024 to 2025: 4,764.8 to 4,706.8 thousand (-58.0; -1.22%)", fontsize=6.4, ha="left",
        va="top", color="#222222")
ax.set_xlim(2014.5, 2026.0)
ax.set_ylim(0, 6400)
ax.set_ylabel("Insured persons\n(thousands)")
ax.set_xticks(YEARS)
ax.set_xticklabels([str(y) for y in YEARS])
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: fmt_thousand(v)))
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "B", "Average sickness-insured persons, 2015-2025")

# ---------------- Panel C: log decomposition and counterfactuals
ax = axes[2]
cats = ["Accident\ncount", "Insured\npersons", "Net\nchange"]
vals = [dec["log_num_effect"], dec["log_den_effect"], dec["log_net"]]
cols = [C_NUM, C_DEN, C_RATIO]
xpos = [0, 1, 2]
ax.bar(xpos, vals, color=cols, width=0.55, edgecolor="white", zorder=3)
ax.axhline(0, color="#333333", lw=0.8, zorder=4)
labels = ["-0.00254\n(-0.25%)", "+0.01225\n(+1.23%)", "+0.00971\n(+0.98%)"]
for xi, v, lab in zip(xpos, vals, labels):
    ax.text(xi, v + (0.00055 if v >= 0 else -0.00055), lab, ha="center", va="bottom" if v >= 0 else "top",
            fontsize=6.5, color="#222222")
ax.set_xticks(xpos)
ax.set_xticklabels(cats)
ax.set_xlim(-0.55, 2.55)
ax.set_ylim(-0.0068, 0.0185)
ax.set_ylabel("Log contribution")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "C", "Decomposition of the 2024-2025 all-accident rate change")
main_pos = ax.get_position()
ax.set_position([main_pos.x0, main_pos.y0, main_pos.width * 0.60, main_pos.height])

ins = fig.add_axes([main_pos.x0 + main_pos.width * 0.66, main_pos.y0 - 0.004, main_pos.width * 0.34, main_pos.height + 0.008])
ins_cats = ["2024\nactual", "2025\nactual", "2025 if\ninsured\n2024", "2025 if\naccidents\n2024"]
ins_vals = [919.56, 928.53, 917.2, 930.9]
ins_cols = [C_RATE, C_RATE, "#9BC2DD", "#9BC2DD"]
ins.bar([0, 1, 2, 3], ins_vals, color=ins_cols, width=0.58, edgecolor="white", zorder=3)
for xi, v in enumerate(ins_vals):
    ins.text(xi, v + 4.5, f"{v:.1f}" if v != 919.56 and v != 928.53 else f"{v:.2f}", ha="center", va="bottom",
             fontsize=6.0, color="#222222")
ins.set_xticks([0, 1, 2, 3])
ins.set_xticklabels(ins_cats, fontsize=5.6)
ins.set_ylim(0, 1080)
ins.set_yticks([0, 500, 1000])
ins.tick_params(axis="y", labelsize=5.8)
ins.set_title("Rate per 100,000", fontsize=6.4, pad=2)
ins.grid(axis="y", color="#DDDDDD", lw=0.4, zorder=0)
ins.spines[["top", "right"]].set_visible(False)

# ---------------- Panel D: DPP counterfactual
ax = axes[3]
dpp_cats = ["2024 rate\nas published", "2024 rate if all\nDPP added"]
dpp_vals = [919.56, 765.5]
ax.bar([0, 1], dpp_vals, color=[C_RATE, "#B5651D"], width=0.46, edgecolor="white", zorder=3)
ax.axhline(928.53, color="#444444", lw=0.9, ls=(0, (4, 2)), zorder=4)
ax.text(1.55, 993.0, "2025 published rate 928.53", ha="right", va="bottom", fontsize=6.3, color="#222222")
for xi, v, lab in zip([0, 1], dpp_vals, ["919.56", "765.5"]):
    ax.text(xi, v + 12, lab, ha="center", va="bottom", fontsize=6.7, color="#222222")
ax.text(0.5, 0.965, "2024-2025 change: +0.98% as published vs +21.30% if all DPP added (upper bound)", transform=ax.transAxes,
        ha="center", va="top", fontsize=6.3, color="#222222")
ax.text(0.5, 0.885, "2024 denominator: 4,764.8 (published) vs 5,723.7 thousand (all 958,918 end-2024 DPP registrations added; +20.13%)",
        transform=ax.transAxes, ha="center", va="top", fontsize=6.1, color="#333333")
ax.set_xticks([0, 1])
ax.set_xticklabels(dpp_cats)
ax.set_xlim(-0.6, 1.6)
ax.set_ylim(0, 1400)
ax.set_ylabel("Rate per 100,000\ninsured persons")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "D", "DPP upper-bound illustration for 2024 and the 2024-2025 change")

f1_stem = "Figure1_Czech_rates_denominator_decomposition"
save(fig, f1_stem)
plt.close(fig)

src1 = FIG / "Figure1_source.csv"
with open(src1, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "year_or_period", "series", "value", "unit", "flag"])
    for y in YEARS:
        flag = "covid" if y in (2020, 2021) else ("dpp_clean_series" if y >= 2024 else "")
        w.writerow(["A", y, "rate_all_per100k", f'{float(P[y]["rate_all_per100k"])}', "per_100000", flag])
        w.writerow(["A", y, "rate_gt3_per100k", f'{float(P[y]["rate_gt3_per100k"])}', "per_100000", flag])
    for y in YEARS:
        flag = "dpp_clean_series" if y >= 2024 else ""
        w.writerow(["B", y, "insured_total_k", f'{float(P[y]["insured_total_k"])}', "thousand", flag])
    w.writerow(["C", "2024-2025", "log_accident_effect", f'{dec["log_num_effect"]}', "log", ""])
    w.writerow(["C", "2024-2025", "log_insured_effect", f'{dec["log_den_effect"]}', "log", ""])
    w.writerow(["C", "2024-2025", "log_net_effect", f'{dec["log_net"]}', "log", ""])
    w.writerow(["C", "2024-2025", "accident_change_pct", f'{dec["numerator_change_pct"]}', "percent", ""])
    w.writerow(["C", "2024-2025", "insured_change_pct", f'{dec["denominator_change_pct"]}', "percent", ""])
    w.writerow(["C", "2024-2025", "rate_change_pct", f'{dec["rate_change_pct"]}', "percent", ""])
    w.writerow(["C", "2024", "rate_2024", f'{dec["rate_2024"]}', "per_100000", ""])
    w.writerow(["C", "2025", "rate_2025", f'{dec["rate_2025"]}', "per_100000", ""])
    w.writerow(["C", "2025", "counterfactual_rate_insured_2024", f'{dec["counterfactual_rate_2025_if_insured_2024"]}', "per_100000", "counterfactual"])
    w.writerow(["C", "2025", "counterfactual_rate_accidents_2024", f'{dec["counterfactual_rate_2025_if_accidents_2024"]}', "per_100000", "counterfactual"])
    w.writerow(["D", "2024", "insured_2024_published_k", f'{P[2024]["insured_total_k"]}', "thousand", ""])
    w.writerow(["D", "2024", "insured_2024_if_dpp_included_k", f'{dpp["raw_uncleaned_2024_denominator_k_approx"]}', "thousand", "counterfactual"])
    w.writerow(["D", "2024", "dpp_inflation_pct", f'{dpp["raw_inflation_pct"]}', "percent", ""])
    w.writerow(["D", "2024", "dpp_registrations_added_n", f'{dpp["cssz_emp_increase_2024"]}', "count", ""])
    w.writerow(["D", "2024", "rate_2024_published", f'{dpp["rate_2024_published"]}', "per_100000", ""])
    w.writerow(["D", "2024", "rate_2024_if_dpp_included", f'{dpp["rate_2024_if_uncleaned_denominator"]}', "per_100000", "counterfactual"])
    w.writerow(["D", "2025", "rate_2025_published", f'{dec["rate_2025"]}', "per_100000", ""])
    w.writerow(["D", "2024-2025", "rate_change_published_pct", f'{dpp["rate_change_2024_2025_published_pct"]}', "percent", ""])
    w.writerow(["D", "2024-2025", "rate_change_if_dpp_included_pct", f'{dpp["rate_change_2024_2025_if_2024_uncleaned_pct"]}', "percent", "counterfactual"])

# ================================================================== Figure 2
gt3_rate = [float(E[y]["domestic_gt3_rate"]) for y in EYEARS]
esaw_sinc = [float(E[y]["esaw_dge4_sinc"]) for y in EYEARS]
fatal_dom = [float(E[y]["domestic_fatal_rate"]) for y in EYEARS]
fatal_esaw = [float(E[y]["esaw_fatal_sinc"]) for y in EYEARS]
ratio_fatal = [float(E[y]["ratio_fatal_sinc_to_domestic_fatal"]) for y in EYEARS]
ratio_sinc = [float(E[y]["ratio_sinc_to_domestic_gt3"]) for y in EYEARS]

assert ratio_sinc[0] == 0.9563 and ratio_sinc[-1] == 0.7464
assert ratio_fatal[0] == 1.1753 and ratio_fatal[-2] == 1.2593 and ratio_fatal[-1] == 1.4558

fig, axes = plt.subplots(3, 1, figsize=(W, 9.2))
fig.subplots_adjust(left=0.090, right=0.965, top=0.950, bottom=0.066, hspace=0.58)

# ---------------- Panel A: ESAW vs national >3-day rate
ax = axes[0]
ax.fill_between(EYEARS, esaw_sinc, gt3_rate, color="#F2E3EA", zorder=1)
ax.plot(EYEARS, gt3_rate, color=C_DOMF, lw=1.25, marker="o", ms=2.4, mfc="white", mew=0.6, zorder=4,
        label="National >3-day rate")
ax.plot(EYEARS, esaw_sinc, color=C_ESAW, lw=1.25, marker="s", ms=2.3, mfc="white", mew=0.6, zorder=4,
        label="ESAW standardised non-fatal rate")
ax.annotate("2015: 1,012.23 vs 968.02\n(-4.37%)", xy=(2015, 1012.23), xytext=(2015.25, 1068.0), fontsize=6.5,
            ha="left", va="center", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("2024: 897.33 vs 669.81\n(-25.36%)", xy=(2024, 897.33), xytext=(2020.4, 1068.0), fontsize=6.5,
            ha="left", va="center", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.set_xlim(2014.5, 2025.4)
ax.set_ylim(600, 1100)
ax.set_ylabel("Rate per 100,000")
ax.set_xticks(EYEARS)
ax.set_xticklabels([str(y) for y in EYEARS])
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "A", "ESAW standardised non-fatal rate and national more-than-3-day rate, 2015-2024")
ax.legend(loc="lower left", ncol=2, frameon=False, handlelength=1.7, columnspacing=1.0, bbox_to_anchor=(0.0, -0.02))

# ---------------- Panel B: three-factor decomposition
ax = axes[1]
groups = ["Numerator\nfactor", "Denominator-\nscope factor", "Standardisation\nfactor", "Ratio\n(product)"]
v23 = [e23["num_factor_acn_over_domestic"], e23["den_factor_insured_over_esaw_employed"], e23["std_factor"], e23["identity_product"]]
v24 = [e24["num_factor_acn_over_domestic"], e24["den_factor_insured_over_esaw_employed"], e24["std_factor"], e24["identity_product"]]
x = [0, 1, 2, 3]
bw = 0.34
ax.bar([i - bw / 2 for i in x], v23, width=bw, color="#9BC2DD", edgecolor="white", zorder=3, label="2023")
ax.bar([i + bw / 2 for i in x], v24, width=bw, color=C_NUM, edgecolor="white", zorder=3, label="2024")
ax.axhline(1.0, color="#333333", lw=0.8, ls=(0, (3, 2)), zorder=4)
for xi, a, b in zip(x, v23, v24):
    ax.text(xi - bw / 2, a + 0.018, f"{a:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", zorder=6), zorder=7)
    ax.text(xi + bw / 2, b + 0.018, f"{b:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", zorder=6), zorder=7)
ax.text(3.0, 1.30, "0.6144 x 1.3583 x 0.9096 = 0.7591\n0.5856 x 1.3788 x 0.9244 = 0.7464", ha="center", va="bottom",
        fontsize=6.0, color="#333333")
ax.set_xticks(x)
ax.set_xticklabels(groups)
ax.set_xlim(-0.55, 3.55)
ax.set_ylim(0, 1.62)
ax.set_ylabel("Factor value")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "B", "Three-factor decomposition of the ESAW/national ratio, 2023 and 2024")
ax.legend(loc="upper left", ncol=2, frameon=False, handlelength=1.4, columnspacing=0.9, bbox_to_anchor=(0.0, 0.99))

# ---------------- Panel C: fatal comparison
ax = axes[2]
ax.plot(EYEARS, fatal_dom, color=C_DOMF, lw=1.25, marker="o", ms=2.4, mfc="white", mew=0.6, zorder=4,
        label="National fatal rate")
ax.plot(EYEARS, fatal_esaw, color=C_ESAW, lw=1.25, marker="s", ms=2.3, mfc="white", mew=0.6, zorder=4,
        label="ESAW standardised fatal rate")
ax.annotate("2023: 2.04 vs 1.62\n(+25.93%)", xy=(2023, 2.04), xytext=(2021.1, 3.25), fontsize=6.4,
            ha="left", va="center", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("2024: 2.14 vs 1.47\n(+45.58%)", xy=(2024, 2.14), xytext=(2022.4, 2.45), fontsize=6.4,
            ha="left", va="center", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("2015: 3.42 vs 2.91\n(+17.53%)", xy=(2015, 3.42), xytext=(2015.2, 3.62), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.set_xlim(2014.5, 2025.0)
ax.set_ylim(0, 4.0)
ax.set_ylabel("Fatal rate\nper 100,000")
ax.set_xticks(EYEARS)
ax.set_xticklabels([str(y) for y in EYEARS])
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "C", "ESAW standardised fatal rate and national fatal rate, 2015-2024")
ax.legend(loc="upper right", ncol=2, frameon=False, handlelength=1.7, columnspacing=1.0, bbox_to_anchor=(1.0, 0.99))

f2_stem = "Figure2_Czech_ESAW_gap_factors"
save(fig, f2_stem)
plt.close(fig)

src2 = FIG / "Figure2_source.csv"
with open(src2, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "year_or_period", "series", "value", "unit", "flag"])
    for y in EYEARS:
        w.writerow(["A", y, "domestic_gt3_rate", f'{float(E[y]["domestic_gt3_rate"])}', "per_100000", ""])
        w.writerow(["A", y, "esaw_sinc_rate", f'{float(E[y]["esaw_dge4_sinc"])}', "per_100000", ""])
        w.writerow(["A", y, "ratio_esaw_to_gt3", f'{float(E[y]["ratio_sinc_to_domestic_gt3"])}', "ratio", ""])
    w.writerow(["B", "2023", "num_factor", f'{e23["num_factor_acn_over_domestic"]}', "factor", ""])
    w.writerow(["B", "2023", "den_factor", f'{e23["den_factor_insured_over_esaw_employed"]}', "factor", ""])
    w.writerow(["B", "2023", "std_factor", f'{e23["std_factor"]}', "factor", ""])
    w.writerow(["B", "2023", "ratio_product", f'{e23["identity_product"]}', "factor", ""])
    w.writerow(["B", "2023", "gap_pct_vs_gt3", f'{e23["gap_pct_vs_gt3"]}', "percent", ""])
    w.writerow(["B", "2024", "num_factor", f'{e24["num_factor_acn_over_domestic"]}', "factor", ""])
    w.writerow(["B", "2024", "den_factor", f'{e24["den_factor_insured_over_esaw_employed"]}', "factor", ""])
    w.writerow(["B", "2024", "std_factor", f'{e24["std_factor"]}', "factor", ""])
    w.writerow(["B", "2024", "ratio_product", f'{e24["identity_product"]}', "factor", ""])
    w.writerow(["B", "2024", "gap_pct_vs_gt3", f'{e24["gap_pct_vs_gt3"]}', "percent", ""])
    for y in EYEARS:
        w.writerow(["C", y, "domestic_fatal_rate", f'{float(E[y]["domestic_fatal_rate"])}', "per_100000", ""])
        w.writerow(["C", y, "esaw_fatal_sinc", f'{float(E[y]["esaw_fatal_sinc"])}', "per_100000", ""])
        gift = round((float(E[y]["ratio_fatal_sinc_to_domestic_fatal"]) - 1) * 100, 2)
        w.writerow(["C", y, "fatal_gap_pct", f'{gift}', "percent", ""])

print("figures written:")
for p in sorted(FIG.glob("Figure*")):
    print(" ", p.name, p.stat().st_size)
