# -*- coding: utf-8 -*-
"""round-027 candidate 3 (Czech ČSÚ work accident & DPN 2015-2025 measurement audit) stage 1 data check.
Reads frozen sources from the round-027 radar cache, copies them to a frozen _cache folder,
re-parses Table 4.12 and Table 4.1 from the 2025 report PDF and the 2024 report DOCX,
runs internal-consistency assertions, and writes manifest / check / analysis JSON.
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import zipfile

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
RADAR = os.path.abspath(os.path.join(HERE, "..", "..", "round027_radar", "_cache_r27"))
OUT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段1-B-捷克工作事故统计测量审计"))
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

FILES = {
    "cz_2025_report.pdf": ("cz_26000425p2.pdf",
                           "https://csu.gov.cz/docs/107508/9c607d15-1a7d-b93a-f9b5-f486d0b11954/26000425p2.pdf?version=1.1"),
    "cz_2024_report.docx": ("cz_26000424p2a.pdf",
                            "https://csu.gov.cz/docs/107508/59da55c9-9377-e3c3-4251-66b6fc817ef1/26000424p2a.docx?version=1.1"),
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num_int(s):
    s = s.replace("\u00a0", " ").replace(" ", "").replace("\u202f", "")
    return int(s)


def num_float(s):
    s = s.replace("\u00a0", " ").replace(" ", "").replace("\u202f", "").replace(",", ".")
    return float(s)


def pct(new, old):
    return round((new / old - 1) * 100, 2)


# ---- 1. freeze sources
manifest = {"created_at": datetime.datetime.now().isoformat(timespec="seconds"), "files": []}
for dst_name, (src_name, url) in FILES.items():
    src = os.path.join(RADAR, src_name)
    dst = os.path.join(CACHE, dst_name)
    if not os.path.exists(dst):
        shutil.copy2(src, dst)
    assert sha256(src) == sha256(dst)
    manifest["files"].append({
        "file": dst_name,
        "origin": url,
        "source_cache_file": src_name,
        "bytes": os.path.getsize(dst),
        "sha256": sha256(dst),
        "sha256_16": sha256(dst)[:16],
    })
with open(os.path.join(OUT_DIR, "stage1_cz_source_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)

# ---- 2. 2025 PDF parse
pdf = pymupdf.open(os.path.join(CACHE, "cz_2025_report.pdf"))
pages = [pdf[i].get_text(sort=True) for i in range(pdf.page_count)]
alltext = "\n".join(pages)

checks = []


def ck(name, cond, val=None):
    checks.append({"check": name, "pass": bool(cond), "value": val})


ck("pdf_pages_91", pdf.page_count == 91, pdf.page_count)

# Table 4.12 (page index 38): 2015-2025, 12 numeric cells after year
t412 = {}
for line in pages[38].splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) == 13 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
        y = int(parts[0])
        nums = [num_int(x) for x in parts[1:]]
        t412[y] = {
            "all": nums[0], "all_m": nums[1], "all_w": nums[2],
            "gt3": nums[3], "gt3_m": nums[4], "gt3_w": nums[5],
            "severe": nums[6], "severe_m": nums[7], "severe_w": nums[8],
            "fatal": nums[9], "fatal_m": nums[10], "fatal_w": nums[11],
        }
ck("t412_years_2015_2025", sorted(t412.keys()) == list(range(2015, 2026)), sorted(t412.keys()))
for y, r in sorted(t412.items()):
    ck(f"t412_{y}_all_sum", r["all"] == r["all_m"] + r["all_w"], r["all"])
    ck(f"t412_{y}_gt3_sum", r["gt3"] == r["gt3_m"] + r["gt3_w"], r["gt3"])
    ck(f"t412_{y}_severe_sum", r["severe"] == r["severe_m"] + r["severe_w"], r["severe"])
    ck(f"t412_{y}_fatal_sum", r["fatal"] == r["fatal_m"] + r["fatal_w"], r["fatal"])

for y, k, v in [(2015, "all", 46331), (2015, "gt3", 45621), (2015, "severe", 1311), (2015, "fatal", 131),
                (2024, "all", 43815), (2024, "fatal", 70), (2025, "all", 43704), (2025, "gt3", 42541),
                (2025, "severe", 783), (2025, "fatal", 87)]:
    ck(f"t412_{y}_{k}", t412[y][k] == v, t412[y][k])

# Table 4.1 insured persons (thousands) page index 14
ins = {}
for line in pages[14].splitlines():
    parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
    if len(parts) >= 10 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
        try:
            ins[int(parts[0])] = num_float(parts[1])
        except Exception:
            pass
ck("insured_2015", abs(ins.get(2015, 0) - 4507.0) < 0.05, ins.get(2015))
ck("insured_2024", abs(ins.get(2024, 0) - 4764.8) < 0.05, ins.get(2024))
ck("insured_2025", abs(ins.get(2025, 0) - 4706.8) < 0.05, ins.get(2025))
ck("insured_years_11", sorted(ins.keys()) == list(range(2015, 2026)), sorted(ins.keys()))

rate = {y: round(t412[y]["all"] / (ins[y] * 1000) * 100000, 1) for y in t412 if y in ins}
frate = {y: round(t412[y]["fatal"] / (ins[y] * 1000) * 100000, 2) for y in t412 if y in ins}
ck("rate_2015", abs(rate[2015] - 1028.0) < 0.1, rate[2015])
ck("rate_2024", abs(rate[2024] - 919.6) < 0.1, rate[2024])
ck("rate_2025", abs(rate[2025] - 928.5) < 0.1, rate[2025])
ck("frate_2015", abs(frate[2015] - 2.91) < 0.01, frate[2015])
ck("frate_2025", abs(frate[2025] - 1.85) < 0.01, frate[2025])

# text notes
for key, needle in [
    ("dpp_note", "Od roku 2024 nejsou zahrnuty osoby pracující na základě DPP"),
    ("dup_2022_note", "Údaje za rok 2022 nejsou z metodických důvodů srovnatelné"),
    ("esaw_677", "677"),
    ("esaw_rank16", "16. místo"),
    ("esaw_eu27_1500", "1 500"),
]:
    ck("text_" + key, needle in alltext, needle[:40])

# ---- 3. 2024 report DOCX overlap years
z = zipfile.ZipFile(os.path.join(CACHE, "cz_2024_report.docx"))
xml = z.read("word/document.xml").decode("utf-8")
t = re.sub(r"<[^>]+>", " ", xml)
t = re.sub(r"\s+", " ", t)
# overlap check via 2024 report text snippets + the 2024 Table 4.12 segment
m = re.search(r"2014 45 058 .*?2024 43 815", t)
ck("docx_has_t412_2014_2024_segment", bool(m), bool(m))
snips = {
    "2024_all_43815": "43 815" in t,
    "2015_all_46331": "46 331" in t,
    "2015_fatal_131": "131" in t,
}
for k, v in snips.items():
    ck("docx_" + k, v, v)

# ---- 4. summary analysis
summary = {
    "years": sorted(t412.keys()),
    "acc_2015_2025": [t412[2015]["all"], t412[2025]["all"]],
    "acc_2015_2025_pct": pct(t412[2025]["all"], t412[2015]["all"]),
    "acc_2020_2021_pct": pct(t412[2021]["all"], t412[2020]["all"]),
    "acc_2024_2025_pct": pct(t412[2025]["all"], t412[2024]["all"]),
    "gt3_2015": t412[2015]["gt3"], "gt3_2025": t412[2025]["gt3"],
    "gt3_share_2015": round(t412[2015]["gt3"] / t412[2015]["all"] * 100, 2),
    "gt3_share_2025": round(t412[2025]["gt3"] / t412[2025]["all"] * 100, 2),
    "severe_2015_2025": [t412[2015]["severe"], t412[2025]["severe"]],
    "severe_2015_2025_pct": pct(t412[2025]["severe"], t412[2015]["severe"]),
    "severe_2024_2025_pct": pct(t412[2025]["severe"], t412[2024]["severe"]),
    "fatal_2015_2024_2025": [t412[2015]["fatal"], t412[2024]["fatal"], t412[2025]["fatal"]],
    "fatal_2015_2025_pct": pct(t412[2025]["fatal"], t412[2015]["fatal"]),
    "fatal_2024_2025_pct": pct(t412[2025]["fatal"], t412[2024]["fatal"]),
    "insured_2015_2024_2025": [ins[2015], ins[2024], ins[2025]],
    "insured_2024_2025_pct": pct(ins[2025], ins[2024]),
    "insured_2015_2024_pct": pct(ins[2024], ins[2015]),
    "rate_2015_2024_2025": [rate[2015], rate[2024], rate[2025]],
    "rate_2015_2025_pct": pct(rate[2025], rate[2015]),
    "rate_2024_2025_pct": pct(rate[2025], rate[2024]),
    "fatal_rate_2015_2025": [frate[2015], frate[2025]],
    "yearly": {str(y): t412[y] for y in sorted(t412)},
    "rates": {str(y): rate[y] for y in sorted(rate)},
    "fatal_rates": {str(y): frate[y] for y in sorted(frate)},
}
with open(os.path.join(OUT_DIR, "stage1_cz_check.json"), "w", encoding="utf-8") as f:
    json.dump({"checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
               "n_checks": len(checks),
               "n_pass": sum(1 for c in checks if c["pass"]),
               "n_fail": sum(1 for c in checks if not c["pass"]),
               "checks": checks}, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT_DIR, "stage1_cz_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)

print("checks", len(checks), "pass", sum(1 for c in checks if c["pass"]),
      "fail", sum(1 for c in checks if not c["pass"]))
for c in checks:
    if not c["pass"]:
        print("FAIL:", c)
print(json.dumps({k: v for k, v in summary.items() if k not in ("yearly", "rates", "fatal_rates")}, ensure_ascii=False))
