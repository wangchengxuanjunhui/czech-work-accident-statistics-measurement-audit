# -*- coding: utf-8 -*-
"""Freeze stage 2 sources for round-027 candidate 3 (Czech work accident / DPN measurement audit).

Copies the two stage 1 frozen files, downloads the additional official sources (2024 report PDF,
SUIP analytical reports 2024/2025, CSSZ statistical overviews and annual report 2024) and Eurostat
ESAW extracts for Czechia, verifies hashes and writes stage2_cz_source_manifest.json.
"""
import datetime
import hashlib
import json
import os
import shutil
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
STAGE1_CACHE = os.path.abspath(os.path.join(HERE, "..", "stage1", "_cache"))
OUT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段2-B-捷克工作事故统计测量审计"))
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, name):
    dst = os.path.join(CACHE, name)
    if os.path.exists(dst) and os.path.getsize(dst) > 500:
        return dst
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    raw = urllib.request.urlopen(req, timeout=120).read()
    with open(dst, "wb") as f:
        f.write(raw)
    return dst


manifest = {"created_at": datetime.datetime.now().isoformat(timespec="seconds"), "files": []}

# 1. stage 1 frozen files copied verbatim
for name in ["cz_2025_report.pdf", "cz_2024_report.docx"]:
    src = os.path.join(STAGE1_CACHE, name)
    dst = os.path.join(CACHE, name)
    if not os.path.exists(dst):
        shutil.copy2(src, dst)
    assert sha256(src) == sha256(dst)
    manifest["files"].append({
        "file": name,
        "origin": "stage1 frozen copy (round027_czech/stage1/_cache)",
        "is_copy_of_stage1": True,
        "bytes": os.path.getsize(dst),
        "sha256": sha256(dst),
    })

# 2. additional official sources
DOWNLOADS = {
    "cz_2024_report.pdf": "https://csu.gov.cz/docs/107508/041bde57-2368-2444-6224-3c3845755ba7/26000424p2a.pdf?version=1.2",
    "cz_2024_report_full.docx": "https://csu.gov.cz/docs/107508/7e8f328a-cec4-245e-3097-72762669abb4/26000424p2.docx?version=1.2",
    "suip_analyza_2024.pdf": "https://suip.gov.cz/documents/20142/43692/Analyticka_+zprava_o_pracovni_urazovosti_v_CR_v_2024.pdf/ebaca11a-eb11-7a86-690b-8225c3b5bd4a?t=1763109992699",
    "suip_analyza_2025.pdf": "https://suip.gov.cz/documents/20142/43692/Analyticka_+zprava_o_pracovni_urazovosti_v_CR_v_2025.pdf/880b6fca-1243-9e6a-627b-8ae8e46feacd?t=1784295500634",
    "cssz_ukazatele_2026.pdf": "https://www.cssz.gov.cz/documents/20143/3286322/3%20Ukazatele%20z%C3%A1%C5%99%C3%AD%202026.pdf/a8211605-5c1c-d13c-c387-178b85a53c1c",
    "cssz_ukazatele_2024.pdf": "https://www.cssz.cz/documents/20143/2706411/3%20Ukazatele%20z%c3%a1%c5%99%c3%ad%202024.pdf/fa0686a7-c771-d260-94a7-78a397eef17c",
    "cssz_zprava_2024.pdf": "https://www.cssz.cz/documents/20143/99593/Zpr%c3%a1va%20o%20%c4%8dinnosti%20%c4%8cSSZ%20za%20rok%202024.pdf/c782c63d-19e1-2854-38d3-55dea4505efe",
    "mpsv_nem_analyza_2024.pdf": "https://www.mpsv.cz/cms/documents/412fc2b2-76da-d818-7358-de3c0e467a1a/Anal%C3%BDza+v%C3%BDvoje+nemocensk%C3%A9ho+poji%C5%A1t%C4%9Bn%C3%AD+2024+%281%29.pdf?t=1738330062040",
    "hsw_n2_01_CZ.json": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_n2_01?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024",
    "hsw_n2_02_CZ.json": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_n2_02?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024",
    "hsw_mi01_CZ.json": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_mi01?lang=en&geo=CZ&sinceTimePeriod=2013&untilTimePeriod=2024",
}
for name, url in DOWNLOADS.items():
    try:
        dst = fetch(url, name)
        manifest["files"].append({
            "file": name,
            "origin": url,
            "bytes": os.path.getsize(dst),
            "sha256": sha256(dst),
        })
        print("ok", name, os.path.getsize(dst))
    except Exception as e:  # noqa: BLE001
        manifest["files"].append({"file": name, "origin": url, "error": repr(e)})
        print("ERR", name, repr(e))

with open(os.path.join(OUT_DIR, "stage2_cz_source_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)
print("files", len(manifest["files"]), "written")
