# -*- coding: utf-8 -*-
"""Stage 2 build for round-027 candidate 3: Czech CSu work accident and DPN measurement audit.

Reads frozen sources in _cache, builds the 2015-2025 main panel, 2025 industry and size
blocks, the ESAW comparison table and the DPP / revision / ESAW verification tables,
and writes stage2_cz_results.json into the stage 2 directory.
"""
import csv
import datetime
import hashlib
import json
import os
import re
import zipfile

import numpy as np
import pymupdf
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段2-B-捷克工作事故统计测量审计"))
os.makedirs(OUT, exist_ok=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num_int(s):
    s = s.replace("\u00a0", " ").replace("\u202f", " ").replace(" ", "")
    return int(s)


def num_float(s):
    s = s.replace("\u00a0", " ").replace("\u202f", " ").replace(" ", "").replace(",", ".")
    return float(s)


def pct(new, old):
    return round((new / old - 1.0) * 100.0, 2)


def ols_slope(years, vals):
    x = np.asarray(years, dtype=float)
    y = np.asarray(vals, dtype=float)
    lr = stats.linregress(x, y)
    return {"slope_per_year": round(float(lr.slope), 4), "p": round(float(lr.pvalue), 4),
            "r2": round(float(lr.rvalue ** 2), 4), "n_years": int(len(y))}


pdf25 = pymupdf.open(os.path.join(CACHE, "cz_2025_report.pdf"))
pages25 = [pdf25[i].get_text(sort=True) for i in range(pdf25.page_count)]

# ---------- 1. Table 4.12 (2015-2025) ----------
t412 = {}
for line in pages25[38].splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) == 13 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
        y = int(parts[0])
        n = [num_int(x) for x in parts[1:]]
        t412[y] = {
            "all": n[0], "all_m": n[1], "all_w": n[2],
            "gt3": n[3], "gt3_m": n[4], "gt3_w": n[5],
            "severe": n[6], "severe_m": n[7], "severe_w": n[8],
            "fatal": n[9], "fatal_m": n[10], "fatal_w": n[11],
        }
assert sorted(t412) == list(range(2015, 2026))

# ---------- 2. Table 4.1 (insured persons) ----------
ins = {}
for line in pages25[14].splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) == 10 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
        ins[int(parts[0])] = {
            "total_k": num_float(parts[1]), "m_k": num_float(parts[2]), "w_k": num_float(parts[3]),
            "emp_k": num_float(parts[4]), "emp_m_k": num_float(parts[5]), "emp_w_k": num_float(parts[6]),
            "osvc_k": num_float(parts[7]), "osvc_m_k": num_float(parts[8]), "osvc_w_k": num_float(parts[9]),
        }
assert sorted(ins) == list(range(2015, 2026)), sorted(ins)
print("step table 4.1 ok", flush=True)

# precise total insured 2025 from Table 1 on page 49
t1_line = [x for x in pages25[48].splitlines() if x.strip().startswith("Česko celkem")][0]
t1_parts = [x.strip() for x in re.split(r"\s{2,}", t1_line.strip()) if x.strip()]
insured_2025_precise = num_int(t1_parts[1])

# ---------- 3. Table 4: 2025 work accidents by size / sector / NACE ----------
txt_t4 = pages25[73]
t4_total_line = [x for x in txt_t4.splitlines() if x.strip().startswith("Česko celkem")][0]
t4_parts = [x.strip() for x in re.split(r"\s{2,}", t4_total_line.strip()) if x.strip()]
assert len(t4_parts) == 3, t4_parts
t4_total_all = num_int(t4_parts[1])
t4_total_w = num_int(t4_parts[2])

size_rows = {}
size_labels = ["OSVČ", "1–49 zaměstnanců", "50–99 zaměstnanců", "100–249 zaměstnanců",
               "250–499 zaměstnanců", "500 a více zaměstnanců"]
for line in txt_t4.splitlines():
    s = line.strip()
    for lab in size_labels:
        if lab in size_rows:
            continue
        if s == lab or s.startswith(lab + " ") or s.startswith(lab + "\u00a0"):
            if lab == "OSVČ" and s.startswith("OSVČ,"):
                continue
            parts = [x.strip() for x in re.split(r"\s{2,}", s) if x.strip()]
            if len(parts) == 3 and re.fullmatch(r"[\d ]+", parts[1]) and re.fullmatch(r"[\d ]+", parts[2]):
                size_rows[lab] = {"gt3": num_int(parts[1]), "women": num_int(parts[2])}
assert len(size_rows) == 6, size_rows

# NACE sections parser with continuation lines
sec_part = txt_t4.split("podle sekcí CZ–NACE")[1]
sec_lines = [x.strip() for x in sec_part.splitlines() if x.strip()]
nace_rows = {}
pending = None
for s in sec_lines:
    if s.startswith("2025") or s.startswith("-") or "krátká čárka" in s:
        continue
    mm0 = re.match(r"^([A-U]) – (.+)$", s)
    if mm0:
        letter, rest = mm0.group(1), mm0.group(2)
        mm1 = re.search(r"^(.*?)\s{2,}([\d ]+|-)\s{2,}([\d ]+|-)$", rest)
        if mm1:
            nace_rows[letter] = {"label": mm1.group(1).strip(),
                                 "gt3": None if mm1.group(2).strip() == "-" else num_int(mm1.group(2)),
                                 "women": None if mm1.group(3).strip() == "-" else num_int(mm1.group(3))}
            pending = None
        else:
            pending = [letter, rest.strip()]
    elif pending and re.match(r"^([\d ]+|-)\s{2,}([\d ]+|-)$", s):
        m2 = re.match(r"^([\d ]+|-)\s{2,}([\d ]+|-)$", s)
        letter, lab = pending
        nace_rows[letter] = {"label": lab, "gt3": None if m2.group(1).strip() == "-" else num_int(m2.group(1)),
                             "women": None if m2.group(2).strip() == "-" else num_int(m2.group(2))}
        pending = None
assert len(nace_rows) == 20, sorted(nace_rows)
nace_sum = sum(v["gt3"] for v in nace_rows.values() if v["gt3"] is not None)
assert nace_sum == t4_total_all, (nace_sum, t4_total_all)
assert sum(v["gt3"] for v in size_rows.values()) == t4_total_all

# ---------- 4. Figure 4.16 industry rate per 100k insured (2025) ----------
fig_part = pages25[39].split("Graf 4.16")[1].split("Zdroj: ČSÚ")[0]
fig_rates = {}
for line in fig_part.splitlines():
    s = line.strip()
    m1 = re.match(r"^([A-U]) – (.+?)\s+([\d ]+)$", s)
    if m1 and m1.group(1) not in fig_rates:
        fig_rates[m1.group(1)] = num_int(m1.group(3))
    m2 = re.match(r"^CZ-NACE celkem\s+([\d ]+)$", s)
    if m2:
        fig_rates["TOTAL"] = num_int(m2.group(1))
assert len(fig_rates) == 20, fig_rates
print("step table 4 + figure ok", flush=True)

# ---------- 5. text notes ----------
alltext25 = "\n".join(pages25)
alltext25_norm = re.sub(r"\s+", " ", alltext25)
text_checks = {
    "dpp_note_2025": "Od roku 2024 nejsou zahrnuty osoby pracující na základě DPP." in alltext25_norm,
    "dpp_clean_note_2025": "V údajích od roku 2024 byla standardně zpracovávaná data o počtech pojištěnců z ČSSZ dodatečně očištěna o všechny osoby činné na základě dohody o provedení práce" in alltext25_norm,
    "dup_2022_note": "Údaje za rok 2022 nejsou z metodických důvodů srovnatelné s údaji za ostatní roky." in alltext25_norm,
    "mean_904_sentence": "Průměrně poté na 100 tisíc nemocensky pojištěných osob připadalo 904 pracovních úrazů s pracovní neschopností delší než 3 dny." in alltext25_norm,
    "esaw_677": "677" in pages25[41] or "677" in pages25[42],
    "esaw_rank16": "16. místo" in alltext25,
}

# ---------- 6. 2024 report DOCX overlap revision check ----------
z = zipfile.ZipFile(os.path.join(CACHE, "cz_2024_report.docx"))
xml = z.read("word/document.xml").decode("utf-8")
txt24 = re.sub(r"<[^>]+>", " ", xml)
txt24 = re.sub(r"\s+", " ", txt24)
i0 = txt24.find("2014 45 058")
j0 = txt24.find("Zdroj", i0)
seg = txt24[i0:j0]
toks = seg.split()
blocks = []
cur = None
for tok in toks:
    if re.fullmatch(r"20(?:1[4-9]|2[0-4])", tok):
        if cur:
            blocks.append(cur)
        cur = [int(tok), []]
    elif cur is not None and re.fullmatch(r"\d{1,4}", tok):
        cur[1].append(tok)
if cur:
    blocks.append(cur)


def segment(nums):
    sols = []

    def rec(i, acc):
        if len(sols) > 50:
            return
        if i == len(nums):
            if len(acc) == 12 and acc[0] == acc[1] + acc[2] and acc[3] == acc[4] + acc[5] and \
                    acc[6] == acc[7] + acc[8] and acc[9] == acc[10] + acc[11]:
                sols.append(list(acc))
            return
        for take in (1, 2):
            if i + take <= len(nums):
                chunk = "".join(nums[i:i + take])
                if take == 2 and (len(nums[i]) > 3 or len(nums[i + 1]) != 3):
                    continue
                if len(chunk) > 6:
                    continue
                rec(i + take, acc + [int(chunk)])

    rec(0, [])
    return sols


t412_2024report = {}
for y, nums in blocks:
    if y == 2014:
        continue
    ss = segment(nums)
    assert len(ss) == 1, (y, len(ss))
    t412_2024report[y] = ss[0]
rev_cells = []
for y in sorted(t412_2024report):
    a = t412_2024report[y]
    b = t412[y]
    bvec = [b["all"], b["all_m"], b["all_w"], b["gt3"], b["gt3_m"], b["gt3_w"],
            b["severe"], b["severe_m"], b["severe_w"], b["fatal"], b["fatal_m"], b["fatal_w"]]
    for k, (u, v) in enumerate(zip(a, bvec)):
        if u != v:
            rev_cells.append({"year": y, "col": k, "report_2024": u, "report_2025": v})
assert len(rev_cells) == 2, rev_cells
print("step revision ok", flush=True)

# ---------- 7. SUIP reports and CSSZ documents ----------
suip24 = pymupdf.open(os.path.join(CACHE, "suip_analyza_2024.pdf"))
suip25 = pymupdf.open(os.path.join(CACHE, "suip_analyza_2025.pdf"))
st24 = "\n".join(suip24[i].get_text(sort=True) for i in range(suip24.page_count))
st25 = "\n".join(suip25[i].get_text(sort=True) for i in range(suip25.page_count))


def suip_fatal(txt, year):
    mm = re.search(r"^\s*" + str(year) + r"\s+(\d+)\s+(\d+)\s+(\d+)\s*$", txt, re.M)
    assert mm, (year)
    return tuple(int(mm.group(k)) for k in (1, 2, 3))


suip24_fatal_text = "\n".join(suip24[i].get_text(sort=True) for i in range(10, 12))
suip25_fatal_text = "\n".join(suip25[i].get_text(sort=True) for i in range(11, 13))
suip24_fatal = {"2023": suip_fatal(suip24_fatal_text, 2023), "2024": suip_fatal(suip24_fatal_text, 2024)}
suip25_fatal = {"2023": suip_fatal(suip25_fatal_text, 2023), "2024": suip_fatal(suip25_fatal_text, 2024),
                "2025": suip_fatal(suip25_fatal_text, 2025)}
suip25_gt3 = {}
# explicit parse of table 1 rows in SUIP 2025 report
for line in st25.splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) == 5 and re.fullmatch(r"20(?:1[6-9]|2[0-5])", parts[0]) and re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", parts[4]):
        suip25_gt3[parts[0]] = {"suip": num_int(parts[1]), "cbu": num_int(parts[2]), "total": num_int(parts[3])}
assert len(suip25_gt3) == 10, suip25_gt3
assert suip25_gt3["2023"]["total"] == 35763 and suip25_gt3["2024"]["total"] == 35874 and suip25_gt3["2025"]["total"] == 36076
print("step suip ok", flush=True)

# CSSZ annual report 2024
cz2024pdf = pymupdf.open(os.path.join(CACHE, "cssz_zprava_2024.pdf"))
ctext = "\n".join(cz2024pdf[i].get_text(sort=True) for i in range(cz2024pdf.page_count))
ctext_norm = re.sub(r"\s+", " ", ctext)
# Table 16 row: Celkem 280 882 280 252 353 690 4 648 687 4 670 825 5 629 743
m_tab16 = re.search(r"Celkem\s+280 882\s+280 252\s+353 690\s+4 648 687\s+4 670 825\s+5 629 743", ctext_norm)
assert m_tab16, "CSSZ Table 16 row not found"
cssz_emp_2022 = 4648687
cssz_emp_2023 = 4670825
cssz_emp_2024 = 5629743
cssz_employers_2024 = 353690
cssz_emp_increase = cssz_emp_2024 - cssz_emp_2023
cssz_emp_increase_pct = round(cssz_emp_increase / cssz_emp_2023 * 100.0, 1)
assert cssz_emp_increase == 958918 and cssz_emp_increase_pct == 20.5

# CSSZ overview at 30.09.2025
uk26 = pymupdf.open(os.path.join(CACHE, "cssz_ukazatele_2026.pdf"))
u_lines = [x.strip() for x in uk26[0].get_text(sort=True).splitlines() if x.strip()]


def first_big_int(line):
    m = re.search(r"\b\d{1,2} \d{3} \d{3}\b|\b\d{1,3} \d{3}\b", line)
    return num_int(m.group(0))


def row_value(keyword):
    line = [x for x in u_lines if keyword in x][0]
    vals = re.findall(r"\d[\d ]{2,}\d", line)
    return num_int(vals[-1]) if vals else None


# Values at column k 30.09.2025: last numeric value in the row before trailing footnote mark
cssz_2025_total = first_big_int([x for x in u_lines if "5 025 381" in x][0])
cssz_2025_insured_emp = first_big_int([x for x in u_lines if "4 438 074" in x][0])
cssz_2025_dpp_uninsured = first_big_int([x for x in u_lines if "587 307" in x][0])
osvc_line = [x for x in u_lines if "95 692" in x and "95 766" in x][0]
cssz_2025_osvc_insured = num_int(re.findall(r"\d{1,3} \d{3}", osvc_line)[1])
nums0 = [cssz_2025_total, cssz_2025_insured_emp, cssz_2025_dpp_uninsured]

# 2024 report PDF footnote check
p24pdf = pymupdf.open(os.path.join(CACHE, "cz_2024_report.pdf"))
pt24pdf = "\n".join(p24pdf[i].get_text(sort=True) for i in range(p24pdf.page_count))
pt24pdf_norm = re.sub(r"\s+", " ", pt24pdf)
pt24pdf_norm = pt24pdf_norm.replace("pro- ", "").replace("pro-", "")
footnote_2024pdf = ("očištěna o všechny osoby činné na základě dohody o provedení práce" in pt24pdf_norm) or \
                   ("očištěna o všechny osoby činné na základě dohody o provedení" in pt24pdf_norm)
print("2024 pdf footnote snippet:", "očištěn" in pt24pdf_norm, flush=True)

# 2024 full report DOCX footnote 3
zfull = zipfile.ZipFile(os.path.join(CACHE, "cz_2024_report_full.docx"))
xfull = zfull.read("word/document.xml").decode("utf-8")
tfull = re.sub(r"<[^>]+>", " ", xfull)
tfull = re.sub(r"\s+", " ", tfull)
footnote_2024_full_docx = ("standardně zpracovávaná data o počtech pojištěnců za rok 2024 z ČSSZ dodatečně očištěna o všechny osoby činné na základě dohody o provedení práce" in tfull)

# ---------- 8. Eurostat ESAW extracts ----------
def load_esaw(fn):
    return json.load(open(os.path.join(CACHE, fn), encoding="utf-8"))


e01 = load_esaw("hsw_n2_01_CZ.json")
e02 = load_esaw("hsw_n2_02_CZ.json")
emi = load_esaw("hsw_mi01_CZ.json")


def esaw_get(d, dims_map):
    ids = d["id"]
    sizes = d["size"]
    pos = 0
    for i, dim in enumerate(ids):
        idx = d["dimension"][dim]["category"]["index"]
        code = dims_map[dim]
        if code not in idx:
            return None
        pos = pos * sizes[i] + idx[code]
    return d["value"].get(str(pos))


esaw = {}
for y in range(2013, 2025):
    ys = str(y)
    esaw[y] = {
        "dge4_total_nr": esaw_get(e01, {"freq": "A", "unit": "NR", "nace_r2": "TOTAL", "sex": "T", "geo": "CZ", "time": ys}),
        "dge4_total_rt": esaw_get(e01, {"freq": "A", "unit": "RT_INC", "nace_r2": "TOTAL", "sex": "T", "geo": "CZ", "time": ys}),
        "dge4_acn_nr": esaw_get(e01, {"freq": "A", "unit": "NR", "nace_r2": "A_C-N", "sex": "T", "geo": "CZ", "time": ys}),
        "dge4_acn_rt": esaw_get(e01, {"freq": "A", "unit": "RT_INC", "nace_r2": "A_C-N", "sex": "T", "geo": "CZ", "time": ys}),
        "dge4_sinc": esaw_get(emi, {"freq": "A", "unit": "RT_SINC", "age": "TOTAL", "sex": "T", "severity": "D_GE4", "nace_r2": "A_C-N", "geo": "CZ", "time": ys}),
        "dge4_mi_nr": esaw_get(emi, {"freq": "A", "unit": "NR", "age": "TOTAL", "sex": "T", "severity": "D_GE4", "nace_r2": "A_C-N", "geo": "CZ", "time": ys}),
        "fatal_total_nr": esaw_get(e02, {"freq": "A", "unit": "NR", "nace_r2": "TOTAL", "geo": "CZ", "time": ys}),
        "fatal_total_rt": esaw_get(e02, {"freq": "A", "unit": "RT_INC", "nace_r2": "TOTAL", "geo": "CZ", "time": ys}),
        "fatal_acn_nr": esaw_get(emi, {"freq": "A", "unit": "NR", "age": "TOTAL", "sex": "T", "severity": "FAT", "nace_r2": "A_C-N", "geo": "CZ", "time": ys}),
        "fatal_sinc": esaw_get(emi, {"freq": "A", "unit": "RT_SINC", "age": "TOTAL", "sex": "T", "severity": "FAT", "nace_r2": "A_C-N", "geo": "CZ", "time": ys}),
    }
assert esaw[2023]["dge4_sinc"] == 676.8, esaw[2023]
assert esaw[2023]["fatal_total_nr"] == 78

# ESAW NACE section-level 2023 / 2024 (NR, RT_INC)
nace_codes = [c for c in e01["dimension"]["nace_r2"]["category"]["index"].keys() if re.fullmatch(r"[A-U]", c)]
esaw_nace = {}
for c in nace_codes:
    esaw_nace[c] = {}
    for y in ["2023", "2024"]:
        esaw_nace[c][y] = {
            "nr": esaw_get(e01, {"freq": "A", "unit": "NR", "nace_r2": c, "sex": "T", "geo": "CZ", "time": y}),
            "rt": esaw_get(e01, {"freq": "A", "unit": "RT_INC", "nace_r2": c, "sex": "T", "geo": "CZ", "time": y}),
        }

# ---------- 9. main panel rows ----------
rows = []
for y in range(2015, 2026):
    r = t412[y]
    ii = ins[y]
    rate_all = round(r["all"] / (ii["total_k"] * 1000.0) * 100000.0, 2)
    rate_gt3 = round(r["gt3"] / (ii["total_k"] * 1000.0) * 100000.0, 2)
    rate_sev = round(r["severe"] / (ii["total_k"] * 1000.0) * 100000.0, 2)
    rate_fat = round(r["fatal"] / (ii["total_k"] * 1000.0) * 100000.0, 2)
    rows.append({
        "year": y,
        "accidents_all": r["all"], "accidents_men": r["all_m"], "accidents_women": r["all_w"],
        "gt3_all": r["gt3"], "gt3_men": r["gt3_m"], "gt3_women": r["gt3_w"],
        "severe_all": r["severe"], "severe_men": r["severe_m"], "severe_women": r["severe_w"],
        "fatal_all": r["fatal"], "fatal_men": r["fatal_m"], "fatal_women": r["fatal_w"],
        "short_le3_all": r["all"] - r["gt3"],
        "insured_total_k": ii["total_k"], "insured_men_k": ii["m_k"], "insured_women_k": ii["w_k"],
        "employees_k": ii["emp_k"], "employees_men_k": ii["emp_m_k"], "employees_women_k": ii["emp_w_k"],
        "osvc_k": ii["osvc_k"],
        "rate_all_per100k": rate_all,
        "rate_gt3_per100k": rate_gt3,
        "rate_severe_per100k": rate_sev,
        "rate_fatal_per100k": rate_fat,
        "rate_all_men_per100k": round(r["all_m"] / (ii["m_k"] * 1000.0) * 100000.0, 2),
        "rate_all_women_per100k": round(r["all_w"] / (ii["w_k"] * 1000.0) * 100000.0, 2),
        "rate_gt3_men_per100k": round(r["gt3_m"] / (ii["m_k"] * 1000.0) * 100000.0, 2),
        "rate_gt3_women_per100k": round(r["gt3_w"] / (ii["w_k"] * 1000.0) * 100000.0, 2),
        "rate_fatal_men_per100k": round(r["fatal_m"] / (ii["m_k"] * 1000.0) * 100000.0, 2),
        "rate_fatal_women_per100k": round(r["fatal_w"] / (ii["w_k"] * 1000.0) * 100000.0, 2),
        "rate_all_employees_only_per100k": round(r["all"] / (ii["emp_k"] * 1000.0) * 100000.0, 2),
        "short_share_pct": round((r["all"] - r["gt3"]) / r["all"] * 100.0, 2),
        "gt3_share_pct": round(r["gt3"] / r["all"] * 100.0, 2),
        "flag_covid": 1 if y in (2020, 2021) else 0,
        "flag_2022_noncomparable": 1 if y == 2022 else 0,
        "flag_dpp_clean_series_start": 1 if y >= 2024 else 0,
    })


def write_csv(name, header, data_rows):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for rr in data_rows:
            w.writerow([rr.get(h, "") for h in header])
    return p


main_header = list(rows[0].keys())
write_csv("cz_main_panel_2015_2025.csv", main_header, rows)

# industry block 2025
ind_rows = []
for c in sorted(nace_rows):
    v = nace_rows[c]
    g = v["gt3"]
    ind_rows.append({
        "nace": c, "label_cz": v["label"], "gt3_2025": g, "women_2025": v["women"],
        "share_of_total_pct": None if g is None else round(g / t4_total_all * 100.0, 2),
        "rate_per100k_insured_2025": fig_rates.get(c),
    })
write_csv("cz_industry_panel_2025.csv",
          ["nace", "label_cz", "gt3_2025", "women_2025", "share_of_total_pct", "rate_per100k_insured_2025"],
          ind_rows)

# size block 2025
size_out = []
for lab, v in size_rows.items():
    size_out.append({"size_class": lab, "gt3_2025": v["gt3"], "women_2025": v["women"],
                     "share_of_total_pct": round(v["gt3"] / t4_total_all * 100.0, 2)})
write_csv("cz_size_panel_2025.csv", ["size_class", "gt3_2025", "women_2025", "share_of_total_pct"], size_out)

# ESAW comparison table
esaw_rows = []
for y in range(2015, 2025):
    row = next(x for x in rows if x["year"] == y)
    e = esaw[y]
    esaw_rows.append({
        "year": y,
        "domestic_all_rate": row["rate_all_per100k"],
        "domestic_gt3_rate": row["rate_gt3_per100k"],
        "domestic_fatal_rate": row["rate_fatal_per100k"],
        "esaw_dge4_total_nr": e["dge4_total_nr"],
        "esaw_dge4_total_rt": e["dge4_total_rt"],
        "esaw_dge4_acn_nr": e["dge4_acn_nr"],
        "esaw_dge4_acn_rt": e["dge4_acn_rt"],
        "esaw_dge4_sinc": e["dge4_sinc"],
        "esaw_fatal_total_nr": e["fatal_total_nr"],
        "esaw_fatal_acn_nr": e["fatal_acn_nr"],
        "esaw_fatal_sinc": e["fatal_sinc"],
        "ratio_sinc_to_domestic_gt3": round(e["dge4_sinc"] / row["rate_gt3_per100k"], 4) if e["dge4_sinc"] else None,
        "ratio_sinc_to_domestic_all": round(e["dge4_sinc"] / row["rate_all_per100k"], 4) if e["dge4_sinc"] else None,
        "ratio_fatal_sinc_to_domestic_fatal": round(e["fatal_sinc"] / row["rate_fatal_per100k"], 4) if e["fatal_sinc"] else None,
    })
write_csv("cz_esaw_comparison_2015_2024.csv", list(esaw_rows[0].keys()), esaw_rows)

esaw_ind_rows = []
for c in sorted(esaw_nace):
    esaw_ind_rows.append({"nace": c, "nr_2023": esaw_nace[c]["2023"]["nr"], "nr_2024": esaw_nace[c]["2024"]["nr"],
                          "rt_2023": esaw_nace[c]["2023"]["rt"], "rt_2024": esaw_nace[c]["2024"]["rt"]})
write_csv("cz_esaw_industry_2024.csv", ["nace", "nr_2023", "nr_2024", "rt_2023", "rt_2024"], esaw_ind_rows)

# ---------- 10. key calculations / decompositions ----------
r15 = rows[0]
r24 = next(x for x in rows if x["year"] == 2024)
r25 = next(x for x in rows if x["year"] == 2025)
r23 = next(x for x in rows if x["year"] == 2023)

decomp_2425 = {
    "rate_2024": r24["rate_all_per100k"], "rate_2025": r25["rate_all_per100k"],
    "rate_change_pct": pct(r25["rate_all_per100k"], r24["rate_all_per100k"]),
    "numerator_change_pct": pct(r25["accidents_all"], r24["accidents_all"]),
    "denominator_change_pct": pct(r25["insured_total_k"], r24["insured_total_k"]),
    "log_num_effect": round(float(np.log(r25["accidents_all"] / r24["accidents_all"])), 5),
    "log_den_effect": round(float(-np.log(r25["insured_total_k"] / r24["insured_total_k"])), 5),
    "log_net": round(float(np.log(r25["rate_all_per100k"] / r24["rate_all_per100k"])), 5),
    "counterfactual_rate_2025_if_insured_2024": round(r25["accidents_all"] / (r24["insured_total_k"] * 1000.0) * 100000.0, 1),
    "counterfactual_rate_2025_if_accidents_2024": round(r24["accidents_all"] / (r25["insured_total_k"] * 1000.0) * 100000.0, 1),
}

# short-absence and gt3 checks
short_checks = {
    "short_2015": r15["short_le3_all"], "short_2024": r24["short_le3_all"], "short_2025": r25["short_le3_all"],
    "short_change_2015_2025_pct": pct(r25["short_le3_all"], r15["short_le3_all"]),
    "short_change_2024_2025_pct": pct(r25["short_le3_all"], r24["short_le3_all"]),
    "gt3_rate_2024": r24["rate_gt3_per100k"], "gt3_rate_2025": r25["rate_gt3_per100k"],
    "gt3_rate_change_2024_2025_pct": pct(r25["rate_gt3_per100k"], r24["rate_gt3_per100k"]),
    "gt3_rate_change_2015_2025_pct": pct(r25["rate_gt3_per100k"], r15["rate_gt3_per100k"]),
    "all_rate_change_2015_2025_pct": pct(r25["rate_all_per100k"], r15["rate_all_per100k"]),
    "report_904_check": round(r25["gt3_all"] / (insured_2025_precise or 4706794) * 100000.0, 2),
    "report_904_diff_to_all_rate_pct": pct(
        round(r25["gt3_all"] / (insured_2025_precise or 4706794) * 100000.0, 2), r25["rate_all_per100k"]),
    "report_904_abs_gap_to_all_rate": round(r25["rate_all_per100k"] - 903.82, 2),
    "all_rate_over_904_pct": round((r25["rate_all_per100k"] / 903.82 - 1) * 100.0, 2),
}
assert round(short_checks["report_904_check"], 1) == 903.8

# revision verification
rev_verification = {
    "revision_cells_2024_vs_2025": rev_cells,
    "n_overlap_years": 10, "n_overlap_cells": 120, "n_revision_cells": len(rev_cells),
    "fatal_2023_2024report": t412_2024report[2023][9], "fatal_2023_2025report": t412[2023]["fatal"],
    "fatal_2023_male_2024report": t412_2024report[2023][10], "fatal_2023_male_2025report": t412[2023]["fatal_m"],
    "suip_2024report_fatal_2023": list(suip24_fatal["2023"]),
    "suip_2024report_fatal_2024": list(suip24_fatal["2024"]),
    "suip_2025report_fatal_2023": list(suip25_fatal["2023"]),
    "suip_2025report_fatal_2024": list(suip25_fatal["2024"]),
    "suip_2025report_fatal_2025": list(suip25_fatal["2025"]),
    "eurostat_2023_fatal_total_nr": esaw[2023]["fatal_total_nr"],
    "eurostat_2024_fatal_total_nr": esaw[2024]["fatal_total_nr"],
    "fatal_2024_2024report": t412_2024report[2024][9], "fatal_2024_2025report": t412[2024]["fatal"],
    "fatal_2024_five_source_agreement": [t412_2024report[2024][9], t412[2024]["fatal"],
                                         suip24_fatal["2024"][2], suip25_fatal["2024"][2], esaw[2024]["fatal_total_nr"]],
    "fatal_2023_four_source_values": {"cs2024_report": 78, "cs2025_report": t412[2023]["fatal"],
                                       "suip2024_report": suip24_fatal["2023"][2],
                                       "suip2025_report": suip25_fatal["2023"][2],
                                       "eurostat_2024_release": esaw[2023]["fatal_total_nr"]},
    "fatal_rate_2023_with_78": round(78 / (r23["insured_total_k"] * 1000.0) * 100000.0, 2),
    "fatal_rate_2023_with_77": r23["rate_fatal_per100k"],
    "fatal_2025_vs_2024_pct": pct(r25["fatal_all"], r24["fatal_all"]),
    "fatal_2025_rate_vs_2024_pct": pct(r25["rate_fatal_per100k"], r24["rate_fatal_per100k"]),
}

# DPP verification / quantification
dpp = {
    "cssz_emp_2024_end": cssz_emp_2024,
    "cssz_employers_2024_end": cssz_employers_2024,
    "cssz_emp_increase_2024": cssz_emp_increase,
    "cssz_emp_increase_pct": cssz_emp_increase_pct,
    "cssz_emp_2023_derived": cssz_emp_2023,
    "cssz_2025_total_employees_sep30": cssz_2025_total,
    "cssz_2025_insured_employees_sep30": cssz_2025_insured_emp,
    "cssz_2025_dpp_without_insurance_sep30": cssz_2025_dpp_uninsured,
    "dpp_share_of_registered_2024_pct": round(cssz_emp_increase / cssz_emp_2024 * 100.0, 2),
    "dpp_share_of_total_employees_2025_pct": round(cssz_2025_dpp_uninsured / cssz_2025_total * 100.0, 2),
    "insured_employees_2024_avg_k": r24["employees_k"],
    "insured_employees_2023_avg_k": r23["employees_k"],
    "raw_uncleaned_2024_denominator_k_approx": round(r24["insured_total_k"] + cssz_emp_increase / 1000.0, 1),
    "rate_2024_published": r24["rate_all_per100k"],
    "rate_2024_if_uncleaned_denominator": round(r24["accidents_all"] / ((r24["insured_total_k"] * 1000.0 + cssz_emp_increase)) * 100000.0, 1),
    "rate_change_2024_2025_published_pct": pct(r25["rate_all_per100k"], r24["rate_all_per100k"]),
    "rate_change_2024_2025_if_2024_uncleaned_pct": round(
        (r25["rate_all_per100k"] / (r24["accidents_all"] / ((r24["insured_total_k"] * 1000.0 + cssz_emp_increase)) * 100000.0) - 1) * 100.0, 2),
    "raw_inflation_pct": round(cssz_emp_increase / (r24["insured_total_k"] * 1000.0) * 100.0, 2),
    "raw_inflation_of_employees_pct": round(cssz_emp_increase / (r24["employees_k"] * 1000.0) * 100.0, 2),
    "footnote_2024_report_pdf_present": footnote_2024pdf,
    "footnote_2024_report_full_docx_present": footnote_2024_full_docx,
    "cssz_2025_osvc_insured_sep30": cssz_2025_osvc_insured,
}
assert cssz_emp_2023 == 4670825, cssz_emp_2023
assert cssz_2025_total == 5025381 and cssz_2025_insured_emp == 4438074 and cssz_2025_dpp_uninsured == 587307, nums0
assert footnote_2024_full_docx is True

# ESAW gap decomposition (exact multiplicative identity)
def esaw_gap(year):
    row = next(x for x in rows if x["year"] == year)
    e = esaw[year]
    dom_gt3 = row["rate_gt3_per100k"]
    esaw_std = e["dge4_sinc"]
    esaw_acn_crude = e["dge4_acn_rt"]
    emp_scoped = e["dge4_acn_nr"] / esaw_acn_crude * 100000.0
    num_f = e["dge4_acn_nr"] / row["gt3_all"]
    den_f = (row["insured_total_k"] * 1000.0) / emp_scoped
    std_f = esaw_std / esaw_acn_crude
    total_f = esaw_std / dom_gt3
    return {
        "year": year, "domestic_gt3_rate": dom_gt3, "esaw_standardised_rate": esaw_std,
        "domestic_all_rate": row["rate_all_per100k"],
        "gap_pct_vs_gt3": pct(esaw_std, dom_gt3), "ratio_vs_gt3": round(total_f, 4),
        "domestic_gt3_n": row["gt3_all"], "esaw_acn_n": e["dge4_acn_nr"],
        "esaw_total_n": e["dge4_total_nr"],
        "num_factor_acn_over_domestic": round(num_f, 4),
        "num_factor_total_over_domestic": round(e["dge4_total_nr"] / row["gt3_all"], 4),
        "num_factor_acn_over_esaw_total": round(e["dge4_acn_nr"] / e["dge4_total_nr"], 4),
        "implied_esaw_employed_acn": round(emp_scoped, 1),
        "insured_total_persons": round(row["insured_total_k"] * 1000.0, 1),
        "den_factor_insured_over_esaw_employed": round(den_f, 4),
        "esaw_acn_crude_rate": esaw_acn_crude,
        "std_factor": round(std_f, 4),
        "identity_product": round(num_f * den_f * std_f, 4),
        "log_contrib_num": round(float(np.log(num_f)), 4),
        "log_contrib_den": round(float(np.log(den_f)), 4),
        "log_contrib_std": round(float(np.log(std_f)), 4),
        "log_total": round(float(np.log(total_f)), 4),
        "fatal_domestic_rate": row["rate_fatal_per100k"],
        "fatal_esaw_sinc": e["fatal_sinc"],
        "fatal_gap_pct": pct(e["fatal_sinc"], row["rate_fatal_per100k"]),
        "fatal_esaw_total_nr": e["fatal_total_nr"], "fatal_esaw_acn_nr": e["fatal_acn_nr"],
    }


esaw_gap_2023 = esaw_gap(2023)
esaw_gap_2024 = esaw_gap(2024)
assert abs(esaw_gap_2023["identity_product"] - esaw_gap_2023["ratio_vs_gt3"]) < 0.001
sections_2023 = sum((esaw_nace[c]["2023"]["nr"] or 0) for c in esaw_nace if len(c) == 1)
sections_2024 = sum((esaw_nace[c]["2024"]["nr"] or 0) for c in esaw_nace if len(c) == 1)
unalloc_2023 = esaw[2023]["dge4_total_nr"] - sections_2023
unalloc_2024 = esaw[2024]["dge4_total_nr"] - sections_2024

# ---------- 11. robustness set ----------
by_year = {x["year"]: x for x in rows}


def series(key, years):
    return [by_year[y][key] for y in years]


rob = {}
# R1 exclusion windows
windows = {"full_2015_2025": list(range(2015, 2026)),
           "excl_2020_2021": [y for y in range(2015, 2026) if y not in (2020, 2021)],
           "excl_2022": [y for y in range(2015, 2026) if y != 2022],
           "excl_2020_2021_2022": [y for y in range(2015, 2026) if y not in (2020, 2021, 2022)],
           "pre_covid_2015_2019": list(range(2015, 2020)),
           "post_2022_2025": list(range(2022, 2026))}
rob["R1_trend_windows"] = {}
for wn, yrs in windows.items():
    rob["R1_trend_windows"][wn] = {
        "n_years": len(yrs),
        "rate_all": ols_slope(yrs, series("rate_all_per100k", yrs)),
        "rate_gt3": ols_slope(yrs, series("rate_gt3_per100k", yrs)),
        "rate_fatal": ols_slope(yrs, series("rate_fatal_per100k", yrs)),
    }

# R2 definition: gt3 vs all
rob["R2_definition"] = {
    "rate_all_2015_2025_pct": pct(r25["rate_all_per100k"], r15["rate_all_per100k"]),
    "rate_gt3_2015_2025_pct": pct(r25["rate_gt3_per100k"], r15["rate_gt3_per100k"]),
    "rate_all_2024_2025_pct": pct(r25["rate_all_per100k"], r24["rate_all_per100k"]),
    "rate_gt3_2024_2025_pct": pct(r25["rate_gt3_per100k"], r24["rate_gt3_per100k"]),
    "gt3_share_2015": r15["gt3_share_pct"], "gt3_share_2025": r25["gt3_share_pct"],
}

# R3 sex-stratified
rob["R3_sex"] = {}
for sx in ["men", "women"]:
    rob["R3_sex"][sx] = {
        "rate_all_2015": r15[f"rate_all_{sx}_per100k"], "rate_all_2024": r24[f"rate_all_{sx}_per100k"],
        "rate_all_2025": r25[f"rate_all_{sx}_per100k"],
        "rate_all_change_2024_2025_pct": pct(r25[f"rate_all_{sx}_per100k"], r24[f"rate_all_{sx}_per100k"]),
        "rate_all_change_2015_2025_pct": pct(r25[f"rate_all_{sx}_per100k"], r15[f"rate_all_{sx}_per100k"]),
        "rate_fatal_2024": r24[f"rate_fatal_{sx}_per100k"], "rate_fatal_2025": r25[f"rate_fatal_{sx}_per100k"],
        "accidents_change_2024_2025_pct": pct(r25[f"accidents_{sx}"], r24[f"accidents_{sx}"]),
        "insured_change_2024_2025_pct": pct(r25[f"insured_{sx}_k"], r24[f"insured_{sx}_k"]),
    }
rob["R3_sex"]["women_share_accidents_2024"] = round(r24["accidents_women"] / r24["accidents_all"] * 100.0, 2)
rob["R3_sex"]["women_share_accidents_2025"] = round(r25["accidents_women"] / r25["accidents_all"] * 100.0, 2)

# R4 denominator employees-only vs total insured
rob["R4_denominator"] = {
    "rate_all_total_insured_2024": r24["rate_all_per100k"], "rate_all_total_insured_2025": r25["rate_all_per100k"],
    "rate_all_total_insured_change_2024_2025_pct": pct(r25["rate_all_per100k"], r24["rate_all_per100k"]),
    "rate_all_employees_only_2024": r24["rate_all_employees_only_per100k"],
    "rate_all_employees_only_2025": r25["rate_all_employees_only_per100k"],
    "rate_all_employees_only_change_2024_2025_pct": pct(r25["rate_all_employees_only_per100k"], r24["rate_all_employees_only_per100k"]),
    "osvc_share_insured_2025_pct": round(r25["osvc_k"] / r25["insured_total_k"] * 100.0, 2),
    "osvc_share_gt3_accidents_2025_pct": round(size_rows["OSVČ"]["gt3"] / t4_total_all * 100.0, 2),
}

# R5 short-absence series
rob["R5_short_absence"] = {
    "short_2015": r15["short_le3_all"], "short_2024": r24["short_le3_all"], "short_2025": r25["short_le3_all"],
    "change_2015_2025_pct": pct(r25["short_le3_all"], r15["short_le3_all"]),
    "change_2024_2025_pct": pct(r25["short_le3_all"], r24["short_le3_all"]),
    "short_share_2015_pct": r15["short_share_pct"], "short_share_2025_pct": r25["short_share_pct"],
    "gt3_change_2015_2025_pct": pct(r25["gt3_all"], r15["gt3_all"]),
    "gt3_change_2024_2025_pct": pct(r25["gt3_all"], r24["gt3_all"]),
}

# R6 DPP counterfactual
rob["R6_dpp_counterfactual"] = {
    "raw_dpp_increase": cssz_emp_increase,
    "raw_inflation_of_insured_total_pct": dpp["raw_inflation_pct"],
    "raw_inflation_of_insured_employees_pct": dpp["raw_inflation_of_employees_pct"],
    "rate_2024_published": dpp["rate_2024_published"],
    "rate_2024_if_uncleaned": dpp["rate_2024_if_uncleaned_denominator"],
    "rate_change_2024_2025_published_pct": dpp["rate_change_2024_2025_published_pct"],
    "rate_change_2024_2025_if_2024_uncleaned_pct": dpp["rate_change_2024_2025_if_2024_uncleaned_pct"],
}

# R7 revision sensitivity
rob["R7_revision_sensitivity"] = {
    "fatal_rate_2023_with_77": rev_verification["fatal_rate_2023_with_77"],
    "fatal_rate_2023_with_78": rev_verification["fatal_rate_2023_with_78"],
    "difference_pct": pct(rev_verification["fatal_rate_2023_with_78"], rev_verification["fatal_rate_2023_with_77"]),
    "fatal_2024_stable_sources": rev_verification["fatal_2024_five_source_agreement"],
    "if_2024_revised_to_69_fatal_2025_vs_2024_pct": round((87 / 69 - 1) * 100.0, 2),
    "published_fatal_2025_vs_2024_pct": round((87 / 70 - 1) * 100.0, 2),
}

# R8 external controls
rob["R8_external_control"] = {
    "esaw_2023_standardised_matches_report": esaw[2023]["dge4_sinc"] == 676.8,
    "esaw_2024_standardised": esaw[2024]["dge4_sinc"],
    "esaw_total_nr_2023": esaw[2023]["dge4_total_nr"], "esaw_total_nr_2024": esaw[2024]["dge4_total_nr"],
    "suip_gt3_2023": suip25_gt3["2023"]["total"], "suip_gt3_2024": suip25_gt3["2024"]["total"],
    "suip_gt3_2025": suip25_gt3["2025"]["total"],
    "suip_minus_esaw_total_nr_2023": suip25_gt3["2023"]["total"] - esaw[2023]["dge4_total_nr"],
    "suip_minus_esaw_total_nr_2024": suip25_gt3["2024"]["total"] - esaw[2024]["dge4_total_nr"],
    "suip_vs_domestic_gt3_2024_pct": pct(suip25_gt3["2024"]["total"], r24["gt3_all"]),
    "suip_vs_domestic_gt3_2025_pct": pct(suip25_gt3["2025"]["total"], r25["gt3_all"]),
    "esaw_gap_2023": esaw_gap_2023, "esaw_gap_2024": esaw_gap_2024,
    "esaw_fatal_2023_vs_domestic_pct": esaw_gap_2023["fatal_gap_pct"],
    "esaw_fatal_2024_vs_domestic_pct": esaw_gap_2024["fatal_gap_pct"],
    "revision_check": rev_verification,
}

# ---------- 12. summary object ----------
summary = {
    "built_at": datetime.datetime.now().isoformat(timespec="seconds"),
    "source_manifest_sha256": sha256(os.path.join(OUT, "stage2_cz_source_manifest.json")),
    "years": [2015, 2025],
    "main_panel": {
        "accidents_2015": r15["accidents_all"], "accidents_2024": r24["accidents_all"], "accidents_2025": r25["accidents_all"],
        "accidents_change_2015_2025_pct": pct(r25["accidents_all"], r15["accidents_all"]),
        "accidents_change_2024_2025_pct": pct(r25["accidents_all"], r24["accidents_all"]),
        "insured_2015_k": r15["insured_total_k"], "insured_2024_k": r24["insured_total_k"], "insured_2025_k": r25["insured_total_k"],
        "insured_change_2015_2025_pct": pct(r25["insured_total_k"], r15["insured_total_k"]),
        "insured_change_2024_2025_pct": pct(r25["insured_total_k"], r24["insured_total_k"]),
        "rate_2015": r15["rate_all_per100k"], "rate_2024": r24["rate_all_per100k"], "rate_2025": r25["rate_all_per100k"],
        "rate_change_2015_2025_pct": pct(r25["rate_all_per100k"], r15["rate_all_per100k"]),
        "rate_change_2024_2025_pct": pct(r25["rate_all_per100k"], r24["rate_all_per100k"]),
        "fatal_2015": r15["fatal_all"], "fatal_2024": r24["fatal_all"], "fatal_2025": r25["fatal_all"],
        "fatal_change_2015_2025_pct": pct(r25["fatal_all"], r15["fatal_all"]),
        "fatal_change_2024_2025_pct": pct(r25["fatal_all"], r24["fatal_all"]),
        "severe_2015": r15["severe_all"], "severe_2024": r24["severe_all"], "severe_2025": r25["severe_all"],
        "severe_change_2015_2025_pct": pct(r25["severe_all"], r15["severe_all"]),
        "severe_change_2024_2025_pct": pct(r25["severe_all"], r24["severe_all"]),
        "fatal_rate_2015": r15["rate_fatal_per100k"], "fatal_rate_2025": r25["rate_fatal_per100k"],
        "gt3_2015": r15["gt3_all"], "gt3_2025": r25["gt3_all"],
        "gt3_change_2015_2025_pct": pct(r25["gt3_all"], r15["gt3_all"]),
        "gt3_change_2024_2025_pct": pct(r25["gt3_all"], r24["gt3_all"]),
        "short_2015": r15["short_le3_all"], "short_2025": r25["short_le3_all"],
        "short_change_2015_2025_pct": pct(r25["short_le3_all"], r15["short_le3_all"]),
        "male_share_2025_pct": round(r25["accidents_men"] / r25["accidents_all"] * 100.0, 1),
        "fatal_male_2025": r25["fatal_men"], "fatal_female_2025": r25["fatal_women"],
    },
    "decomp_2024_2025": decomp_2425,
    "short_checks": short_checks,
    "industry_2025": {
        "total_gt3": t4_total_all, "total_women": t4_total_w,
        "nace_sections_sum": nace_sum, "nace_sections_count": len(nace_rows),
        "top_counts": sorted([{"nace": c, "label": v["label"], "gt3": v["gt3"], "share_pct": round(v["gt3"] / t4_total_all * 100.0, 2)}
                              for c, v in nace_rows.items() if v["gt3"] is not None],
                             key=lambda x: -x["gt3"])[:5],
        "top_rates": sorted([{"nace": c, "rate": fig_rates[c]} for c in fig_rates if c != "TOTAL"],
                            key=lambda x: -x["rate"])[:5],
        "bottom_rates": sorted([{"nace": c, "rate": fig_rates[c]} for c in fig_rates if c != "TOTAL"],
                               key=lambda x: x["rate"])[:3],
        "total_rate_fig": fig_rates["TOTAL"],
        "manufacturing_share_pct": round(nace_rows["C"]["gt3"] / t4_total_all * 100.0, 1),
        "top3_count_share_pct": round(sum(v["gt3"] for k, v in nace_rows.items() if k in ("C", "G", "H")) / t4_total_all * 100.0, 1),
    },
    "size_2025": {
        "total_gt3": t4_total_all,
        "rows": {k: {"gt3": v["gt3"], "share_pct": round(v["gt3"] / t4_total_all * 100.0, 2),
                     "women_share_pct": round(v["women"] / v["gt3"] * 100.0, 2)} for k, v in size_rows.items()},
        "over_500_share_pct": round(size_rows["500 a více zaměstnanců"]["gt3"] / t4_total_all * 100.0, 2),
        "under_50_share_pct": round((size_rows["OSVČ"]["gt3"] + size_rows["1–49 zaměstnanců"]["gt3"]) / t4_total_all * 100.0, 2),
    },
    "revision": rev_verification,
    "dpp": dpp,
    "esaw": {
        "eyebrow_2023": esaw_gap_2023, "esaw_gap_2024": esaw_gap_2024,
        "esaw_sinc_2015": esaw[2015]["dge4_sinc"],
        "esaw_sinc_2024": esaw[2024]["dge4_sinc"],
        "esaw_sinc_change_2015_2024_pct": pct(esaw[2024]["dge4_sinc"], esaw[2015]["dge4_sinc"]),
        "domestic_gt3_rate_2015": r15["rate_gt3_per100k"],
        "domestic_gt3_rate_2024": r24["rate_gt3_per100k"],
        "domestic_gt3_change_2015_2024_pct": pct(r24["rate_gt3_per100k"], r15["rate_gt3_per100k"]),
        "ratio_sinc_to_gt3_2015": round(esaw[2015]["dge4_sinc"] / r15["rate_gt3_per100k"], 4),
        "ratio_sinc_to_gt3_2024": round(esaw[2024]["dge4_sinc"] / r24["rate_gt3_per100k"], 4),
        "gap_pct_sinc_vs_gt3_2015": pct(esaw[2015]["dge4_sinc"], r15["rate_gt3_per100k"]),
        "gap_pct_sinc_vs_gt3_2024": pct(esaw[2024]["dge4_sinc"], r24["rate_gt3_per100k"]),
        "sections_sum_2023": sections_2023, "sections_sum_2024": sections_2024,
        "unallocated_nace_nr_2023": unalloc_2023, "unallocated_nace_nr_2024": unalloc_2024,
        "unallocated_nace_change_pct": pct(unalloc_2024, unalloc_2023),
        "nace_b_nr_2023": esaw_nace["B"]["2023"]["nr"], "nace_b_nr_2024": esaw_nace["B"]["2024"]["nr"],
        "nace_ou_nr_2023": sum((esaw_nace[c]["2023"]["nr"] or 0) for c in esaw_nace if c in "OPQRSTU"),
        "nace_ou_nr_2024": sum((esaw_nace[c]["2024"]["nr"] or 0) for c in esaw_nace if c in "OPQRSTU"),
        "nace_non_acn_2023": esaw[2023]["dge4_total_nr"] - esaw[2023]["dge4_acn_nr"],
        "nace_non_acn_2024": esaw[2024]["dge4_total_nr"] - esaw[2024]["dge4_acn_nr"],
        "esaw_2023_total_nr": esaw[2023]["dge4_total_nr"],
        "esaw_2023_acn_nr": esaw[2023]["dge4_acn_nr"],
        "esaw_2023_sinc": esaw[2023]["dge4_sinc"],
        "esaw_2024_sinc": esaw[2024]["dge4_sinc"],
        "esaw_2024_total_nr": esaw[2024]["dge4_total_nr"],
        "esaw_2024_acn_nr": esaw[2024]["dge4_acn_nr"],
        "suip_gt3_2023": suip25_gt3["2023"]["total"], "suip_gt3_2024": suip25_gt3["2024"]["total"],
        "suip_gt3_2025": suip25_gt3["2025"]["total"],
        "esaw_nace_table": esaw_nace,
    },
    "robustness": rob,
    "text_checks": text_checks,
    "insured_2025_precise": insured_2025_precise,
}
with open(os.path.join(OUT, "stage2_cz_results.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)
print("built stage2_cz_results.json")
print(json.dumps({k: summary[k] for k in ("main_panel", "decomp_2024_2025", "short_checks")}, ensure_ascii=False, indent=1)[:2200])
print("ESAW 2023", json.dumps(esaw_gap_2023, ensure_ascii=False))
print("ESAW 2024", json.dumps(esaw_gap_2024, ensure_ascii=False))
print("DPP", json.dumps(dpp, ensure_ascii=False))
print("REV", json.dumps(rev_verification, ensure_ascii=False))
print("text_checks", text_checks)
