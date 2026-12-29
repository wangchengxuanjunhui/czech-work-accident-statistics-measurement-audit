# -*- coding: utf-8 -*-
"""Compare Table 4.12 values across the 2024 and 2025 ČSÚ reports (overlap years 2015-2024) to detect revisions."""
import json
import os
import re
import zipfile

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
OUT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "..", "阶段1-B-捷克工作事故统计测量审计"))


def parse2025():
    doc = pymupdf.open(os.path.join(CACHE, "cz_2025_report.pdf"))
    pages = [doc[i].get_text(sort=True) for i in range(doc.page_count)]
    out = {}
    for line in pages[38].splitlines():
        parts = [x.strip() for x in re.split(r"\s{2,}", line.strip()) if x.strip()]
        if len(parts) == 13 and re.fullmatch(r"20(?:1[5-9]|2[0-5])", parts[0]):
            nums = [int(x.replace(" ", "").replace("\u00a0", "")) for x in parts[1:]]
            out[int(parts[0])] = nums
    return out


def parse2024():
    z = zipfile.ZipFile(os.path.join(CACHE, "cz_2024_report.docx"))
    x = z.read("word/document.xml").decode("utf-8")
    t = re.sub(r"<[^>]+>", " ", x)
    t = re.sub(r"\s+", " ", t)
    i = t.find("2014 45 058")
    j = t.find("Zdroj", i)
    seg = t[i:j]
    toks = seg.split()
    # split on year tokens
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
        """Return list of 12 integers by merging tokens whose concatenation fits; use sum constraints."""
        solutions = []

        def rec(i, acc):
            if len(solutions) > 50:
                return
            if i == len(nums):
                if len(acc) == 12:
                    # sum constraints
                    if acc[0] == acc[1] + acc[2] and acc[3] == acc[4] + acc[5] and \
                       acc[6] == acc[7] + acc[8] and acc[9] == acc[10] + acc[11]:
                        solutions.append(list(acc))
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
        return solutions

    out = {}
    unresolved = {}
    for y, nums in blocks:
        if y == 2014:
            continue
        sols = segment(nums)
        if len(sols) == 1:
            out[y] = sols[0]
        elif len(sols) > 1:
            out[y] = sols[0]
            unresolved[y] = len(sols)
        else:
            unresolved[y] = 0
    return out, unresolved, t


a25 = parse2025()
a24, unresolved, txt24 = parse2024()
diffs = []
for y in sorted(a24):
    if y in a25 and a24[y] != a25[y]:
        for k, (x, z) in enumerate(zip(a24[y], a25[y])):
            if x != z:
                diffs.append({"year": y, "column_index": k, "2024_report": x, "2025_report": z})

res = {
    "years_2024_report_parsed": sorted(a24.keys()),
    "unresolved": unresolved,
    "revision_cells": diffs,
    "n_revision_cells": len(diffs),
    "2024_rows_equal": a24.get(2024) == a25.get(2024),
    "2024_report_2024_row": a24.get(2024),
    "2025_report_2024_row": a25.get(2024),
}
with open(os.path.join(OUT_DIR, "stage1_cz_revision_check.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "revision_cells"}, ensure_ascii=False))
print("n diffs", len(diffs))
for d in diffs[:40]:
    print(d)
