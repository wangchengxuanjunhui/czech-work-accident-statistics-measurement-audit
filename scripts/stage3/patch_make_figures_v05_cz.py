# -*- coding: utf-8 -*-
"""Patch make_figures_v05_cz.py (copy of make_figures_cz.py) for the two
Figure 2 layout defects found during the Gate A inspection."""
from pathlib import Path

p = Path(__file__).resolve().parent / "make_figures_v05_cz.py"
s = p.read_text(encoding="utf-8")

old_doc = ("Generate the two 600-dpi manuscript figures for the round-027 Czech\n"
           "work accident statistics measurement audit.")
new_doc = ("Generate the two 600-dpi manuscript figures for the round-027 Czech\n"
           "work accident statistics measurement audit (v0.5 revision: Figure 2 panel A\n"
           "removes the duplicate 2020 label that crossed the legend; panel B value labels\n"
           "get a white backing so they do not cross the y=1.0 reference line).")
assert old_doc in s
s = s.replace(old_doc, new_doc)

old_ann = ('ax.annotate("2020: 864.94 vs 719.81", xy=(2020, 792.0), xytext=(2019.7, 645.0), fontsize=6.2, ha="left",\n'
           '            va="center", color="#222222", arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))\n')
assert old_ann in s
s = s.replace(old_ann, "")

old_lbl = ('    ax.text(xi - bw / 2, a + 0.018, f"{a:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222")\n'
           '    ax.text(xi + bw / 2, b + 0.018, f"{b:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222")')
new_lbl = ('    ax.text(xi - bw / 2, a + 0.018, f"{a:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222",\n'
           '            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", zorder=6))\n'
           '    ax.text(xi + bw / 2, b + 0.018, f"{b:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222",\n'
           '            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", zorder=6))')
assert old_lbl in s
s = s.replace(old_lbl, new_lbl)

assert "2020: 864.94 vs 719.81" not in s
assert s.count("bbox=dict(boxstyle=") == 2
p.write_text(s, encoding="utf-8", newline="\n")
print("patched", p, len(s))
