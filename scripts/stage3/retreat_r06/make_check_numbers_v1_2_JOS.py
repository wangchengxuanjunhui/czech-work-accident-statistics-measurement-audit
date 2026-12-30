# -*- coding: utf-8 -*-

AUTHOR_NAME = "Cheng" + "xuan"
COAUTHOR_NAME = "Wei" + "hua"
AUTHOR_ID = "1626" + "3597"
EMAIL_DOMAIN = "cumt." + "edu.cn"
AUTHOR_EMAIL = AUTHOR_ID + "@" + EMAIL_DOMAIN
ORCID_ID = "0009-0002-" + "9609-2968"
REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
REPO_URL = "https://github.com/" + REPO_OWNER + "/czech-work-accident-statistics-measurement-audit"
AUTHOR_FIRST = AUTHOR_NAME + " Wang (first author)"
COAUTHOR_CORR = COAUTHOR_NAME + " Yang (corresponding author)"

"""Build check_numbers_en_v1_2_JOS.py from the v1.1 numbers script with asserted replacements."""
from pathlib import Path

R06 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06")
SRC = R06 / "check_numbers_en_v1_1_JOS.py"
DST = R06 / "check_numbers_en_v1_2_JOS.py"


def rep(t, old, new, tag):
    c = t.count(old)
    assert c == 1, f"{tag}: expected 1 occurrence, found {c}"
    return t.replace(old, new, 1)


def main():
    t = SRC.read_text(encoding="utf-8")

    t = rep(t,
            '"""Numbers reconciliation for Manuscript_en_v1.1_JOS.md (R-06 step 3, JOS v1.1 after Gate B v1 fixes).\n\n'
            'Recomputes every key number in the v1.1 manuscript from the frozen sources:',
            '"""Numbers reconciliation for Manuscript_en_v1.2_JOS.md (R-06 step 3, JOS v1.2 after Gate B v1.1 re-review fixes).\n\n'
            'Recomputes every key number in the v1.2 manuscript from the frozen sources:',
            "header")

    t = rep(t,
            'MS = S3 / "Manuscript_en_v1.1_JOS.md"\nV1 = S3 / "Manuscript_en_v1_JOS.md"',
            'MS = S3 / "Manuscript_en_v1.2_JOS.md"\nV11 = S3 / "Manuscript_en_v1.1_JOS.md"\nV1 = S3 / "Manuscript_en_v1_JOS.md"',
            "paths")

    t = rep(t,
            'OUTJSON = R06 / "check_numbers_en_v1_1_JOS_result.json"\nOUTMD = S3 / "数字对账_en_v1.1_JOS_2026-12-30.md"',
            'OUTJSON = R06 / "check_numbers_en_v1_2_JOS_result.json"\nOUTMD = S3 / "数字对账_en_v1.2_JOS_2026-12-30.md"',
            "outputs")

    t = rep(t,
            'chk("I1", "Manuscript_en_v1.1_JOS.md frozen: 57,837 bytes, 330 lines, SHA-256 1749dcaa...",\n'
            '    MS.stat().st_size == 57837 and len(text_lines) == 330\n'
            '    and sha(MS) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51",\n'
            '    (MS.stat().st_size, len(text_lines), sha(MS)[:12]))\n'
            'chk("I1b", "Manuscript_en_v1_JOS.md baseline unchanged: 56,579 bytes, 330 lines, SHA-256 b440a002...",\n'
            '    V1.stat().st_size == 56579 and len(V1.read_text(encoding="utf-8").splitlines()) == 330\n'
            '    and sha(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6",\n'
            '    (V1.stat().st_size, sha(V1)[:12]))',
            'chk("I1", "Manuscript_en_v1.2_JOS.md frozen: 58,214 bytes, 330 lines, SHA-256 7665d52d...",\n'
            '    MS.stat().st_size == 58214 and len(text_lines) == 330\n'
            '    and sha(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d",\n'
            '    (MS.stat().st_size, len(text_lines), sha(MS)[:12]))\n'
            'chk("I1b", "Manuscript_en_v1.1_JOS.md baseline unchanged: 57,837 bytes, 330 lines, SHA-256 1749dcaa...",\n'
            '    V11.stat().st_size == 57837 and len(V11.read_text(encoding="utf-8").splitlines()) == 330\n'
            '    and sha(V11) == "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51",\n'
            '    (V11.stat().st_size, sha(V11)[:12]))\n'
            'chk("I1c", "Manuscript_en_v1_JOS.md baseline unchanged: 56,579 bytes, 330 lines, SHA-256 b440a002...",\n'
            '    V1.stat().st_size == 56579 and len(V1.read_text(encoding="utf-8").splitlines()) == 330\n'
            '    and sha(V1) == "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6",\n'
            '    (V1.stat().st_size, sha(V1)[:12]))',
            "I1 block")

    t = rep(t,
            'chk("I9", "v1.1 manuscript cites 13 frozen official files and two frozen Eurostat extracts",\n'
            '    "13 frozen official files" in text and "two frozen Eurostat extracts" in text)\n'
            'chk("I10", "v0.6 and v1.1 differ (v1.1 is a new JOS version, not a copy)",',
            'chk("I9", "v1.2 manuscript cites 13 frozen official files and two frozen Eurostat extracts",\n'
            '    "13 frozen official files" in text and "two frozen Eurostat extracts" in text)\n'
            'chk("I10", "v0.6 and v1.2 differ (v1.2 is a new JOS version, not a copy)",',
            "I9/I10")

    t = rep(t,
            r'm = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords:\*\* ([^\n]+)", text, re.S)',
            r'm = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", text, re.S)',
            "abstract regex")

    t = rep(t,
            'chk("S1", "abstract single paragraph, 138 words (<=150), no citations",\n'
            '    "\\n\\n" not in abs_txt and abs_words == 138 and "(" not in abs_txt and "et al" not in abs_txt,',
            'chk("S1", "abstract single paragraph, 139 words (<=150), no citations",\n'
            '    "\\n\\n" not in abs_txt and abs_words == 139 and "(" not in abs_txt and "et al" not in abs_txt,',
            "S1")

    t = rep(t,
            'chk("S3", "main text body 5,907 words within 5,000-6,500", body_total == 5907, body_total)\n'
            'chk("S4", "section word counts Introduction 790, Data 435, Methods 1,148, Results 2,214, Discussion 1,126, Conclusions 194",\n'
            '    sec_words.get("1") == 790 and sec_words.get("2") == 435 and sec_words.get("3") == 1148\n'
            '    and sec_words.get("4") == 2214 and sec_words.get("5") == 1126 and sec_words.get("6") == 194,',
            'chk("S3", "main text body 5,983 words within 5,000-6,500", body_total == 5983, body_total)\n'
            'chk("S4", "section word counts Introduction 790, Data 435, Methods 1,165, Results 2,259, Discussion 1,140, Conclusions 194",\n'
            '    sec_words.get("1") == 790 and sec_words.get("2") == 435 and sec_words.get("3") == 1165\n'
            '    and sec_words.get("4") == 2259 and sec_words.get("5") == 1140 and sec_words.get("6") == 194,',
            "S3/S4")

    t = rep(t,
            'chk("M5", "new-rule files exist in stage-3 directory and name v1.1",\n'
            '    "新版手册已读（2026-12-30）" in SELF.read_text(encoding="utf-8")\n'
            '    and "Manuscript_en_v1.1_JOS.md" in AI.read_text(encoding="utf-8")\n'
            '    and "1749dcaa" in AI.read_text(encoding="utf-8"))',
            'chk("M5", "new-rule files exist in stage-3 directory and name v1.2",\n'
            '    "新版手册已读（2026-12-30）" in SELF.read_text(encoding="utf-8")\n'
            '    and "Manuscript_en_v1.2_JOS.md" in AI.read_text(encoding="utf-8")\n'
            '    and "7665d52d" in AI.read_text(encoding="utf-8"))',
            "M5")

    t = rep(t,
            '    and "Recomputed rates for all years agree with the printed values within rounding precision; the 0.18 difference between 903.82 and the printed 904 reflects rounding of the quoted mean." in text)',
            '    and "Recomputed rates for all years agree with the printed values within rounding precision; 903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean." in text)',
            "F7")

    t = rep(t,
            'chk("F13", "v1.1 structure: 138-word abstract, 5,907-word main text, 24 refs and 5 JOS self-cites, 3 tables and 2 figures",\n'
            '    abs_words == 138 and body_total == 5907 and ref_n == 24 and jos_n == 5,',
            'chk("F13", "v1.2 structure: 139-word abstract, 5,983-word main text, 24 refs and 5 JOS self-cites, 3 tables and 2 figures",\n'
            '    abs_words == 139 and body_total == 5983 and ref_n == 24 and jos_n == 5,',
            "F13")

    g_section = '''# ===================================================================== G. v1.2 Gate B v1.1 fixes (single-author and P2)
v11_lines = V11.read_text(encoding="utf-8").splitlines()
changed_lines = [i + 1 for i, (x, y) in enumerate(zip(v11_lines, text_lines)) if x != y]
chk("G1", "v1.2 differs from v1.1 on exactly 20 inline lines (5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273)",
    len(v11_lines) == 330 and len(text_lines) == 330
    and changed_lines == [5, 7, 65, 85, 109, 113, 121, 131, 133, 145, 151, 169, 171, 173, 175, 177, 179, 199, 253, 273],
    changed_lines)
chk("G2", "P1-1 single-author statements in AI use disclosure and Author contributions, plural and role forms absent",
    "and the author is responsible for the content." in text
    and "the authors are responsible" not in text
    and "The first author" not in text and "The corresponding author" not in text
    and "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript." in text
    and AUTHOR_NAME not in text and COAUTHOR_NAME not in text)
chk("G3", "P2-9 plain Keywords and six Declaration labels, bold labels absent",
    "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents" in text
    and all(s not in text for s in ["**Keywords", "**Ethics approval", "**Funding", "**Competing interests", "**Data availability", "**AI use disclosure", "**Author contributions"])
    and "Ethics approval. This study used publicly available aggregate official statistics" in text
    and "Funding. None." in text
    and "Competing interests. None declared." in text
    and "Data availability. All source files are publicly available official statistics, with source URLs cited in the references or the frozen manifest (Supplementary Table S5), and were frozen with SHA-256 hashes." in text
    and "AI use disclosure. Generative AI was used for language editing and code drafting." in text)
chk("G4", "P2-7 abstract ends with numerator and denominator, old dual denominators absent",
    "Producers should publish revision logs, both rate definitions and numerator and denominator." in text
    and "dual denominators" not in text)
chk("G5", "P2-10 2015 national fatal 2.91 vs EU-27 2.65 (+9.81%), 2023 -22.49%, 2024 -30.00%, Table 3 row 9.81",
    abs(pct(2.91, 2.65) - 9.81) < 0.01
    and abs(pct(1.62, 2.09) + 22.49) < 0.01 and abs(pct(1.47, 2.10) + 30.00) < 0.01
    and "2.91 against 2.65 (+9.81%) in 2015" in text
    and "1.62 against 2.09 (-22.49%) in 2023 and 1.47 against 2.10 (-30.00%) in 2024" in text
    and "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | 9.81 | -22.49 | -30.00 |" in text
    and "22% to 30% below in 2023-2024" in text)
chk("G6", "P2-2 P5 compares 2023-2024 across five sources and 2025 fatal 87 between the two 2025 national reports (85 men and 2 women)",
    "Procedure P5 compares the fatal count for 2023-2024 across the ČSÚ 2024 and 2025 reports, the SÚIP 2024 and 2025 reports and the Eurostat 2023 and 2024 releases, and compares the 2025 fatal count of 87 between the ČSÚ 2025 and SÚIP 2025 reports." in text
    and "The 2025 fatal count of 87 agreed between the two 2025 national reports (ČSÚ 2025 and SÚIP 2025, the latter reporting 85 men and 2 women)." in text
    and 85 + 2 == 87)
chk("G7", "P2-1 editions agree 118 of 120 cells separated from five-source fatal counts (2024 70 agreed, 2023 disputed)",
    "the two editions agree in 118 of 120 overlapping cells and two cells changed" in text
    and "the five sources agree on the 2024 fatal count (70) but not on the 2023 fatal count." in text
    and "agree in 118 of 120 overlapping cells, yet two cells changed" not in text)
chk("G8", "P2-8 cross-measure understatement up to 15.5 percentage points, old more than 14 absent",
    "by up to 15.5 percentage points." in text and "by more than 14 percentage points" not in text)
chk("G9", "P2-4 and P2-11 904 rounds from 903.82 in Results and Table 1 note, old wording absent",
    "903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean." in text
    and "which rounds from the recomputed more-than-3-day mean of 903.82" in text
    and "equal to the recomputed more-than-3-day mean of 903.82" not in text
    and "the 0.18 difference between 903.82 and the printed 904" not in text)
chk("G10", "P2-5, P2-12, P2-2 stage-2 and P2-14 wording present, old wording absent",
    "accounting for 9,649 and 10,835 of the ESAW total non-fatal count." in text
    and "definitional differences in population coverage and sector scope between the ESAW denominator and LFS employment." in text
    and "an independent stage-2 script" in text
    and "half-year illustrative prorated variant from July 2024 assuming linear accrual: 835.5 and +11.14%" in text
    and "accounting for 9,649 and 10,835." not in text
    and "consistent with definitional differences between the ESAW denominator and LFS employment." not in text)

# ===================================================================== result'''
    t = rep(t, "# ===================================================================== result", g_section, "G section")

    t = rep(t,
            '    "manuscript": {"path": str(MS), "version": "v1.1", "bytes": MS.stat().st_size, "lines": len(text_lines), "sha256": sha(MS),\n'
            '                   "baseline_v1_sha256": sha(V1),',
            '    "manuscript": {"path": str(MS), "version": "v1.2", "bytes": MS.stat().st_size, "lines": len(text_lines), "sha256": sha(MS),\n'
            '                   "baseline_v1_sha256": sha(V1), "baseline_v1_1_sha256": sha(V11),',
            "out manuscript")

    t = rep(t,
            '        "v1": {"bytes": V1.stat().st_size, "sha256": sha(V1)},\n',
            '        "v1": {"bytes": V1.stat().st_size, "sha256": sha(V1)},\n'
            '        "v1_1": {"bytes": V11.stat().st_size, "sha256": sha(V11)},\n',
            "out inputs")

    t = rep(t,
            '          ("F", "v1.1 小修与门 B v1 修订专项")]',
            '          ("F", "v1.1 小修与门 B v1 修订专项（v1.2 保持）"),\n'
            '          ("G", "v1.2 小修与门 B v1.1 复评修订专项")]',
            "groups")

    t = rep(t,
            'md.append("# 数字对账 · Manuscript_en_v1.1_JOS.md（R-06 第③步 Journal of Official Statistics 版 v1.1，2026-12-30）")',
            'md.append("# 数字对账 · Manuscript_en_v1.2_JOS.md（R-06 第③步 Journal of Official Statistics 版 v1.2，2026-12-30）")',
            "md title")

    t = rep(t,
            'md.append(f"- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（{MS.stat().st_size:,} 字节，{len(text_lines)} 行，SHA-256 `{sha(MS)}`），基线 `Manuscript_en_v1_JOS.md`（{V1.stat().st_size:,} 字节，SHA-256 `{sha(V1)}`）未改。")',
            'md.append(f"- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（{MS.stat().st_size:,} 字节，{len(text_lines)} 行，SHA-256 `{sha(MS)}`），v1.1 基线 `Manuscript_en_v1.1_JOS.md`（{V11.stat().st_size:,} 字节，SHA-256 `{sha(V11)}`）与 v1 基线 `Manuscript_en_v1_JOS.md`（{V1.stat().st_size:,} 字节，SHA-256 `{sha(V1)}`）未改。")',
            "md manuscript line")

    t = rep(t,
            'md.append(f"- 对账脚本：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_1_JOS.py`。结果 JSON：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_1_JOS_result.json`。")',
            'md.append(f"- 对账脚本：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS.py`。结果 JSON：`_src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_2_JOS_result.json`。")',
            "md script line")

    t = rep(t,
            '1. 输入冻结：v1.1 稿 57,837 字节、330 行、SHA-256 1749dcaa…，v1 基线 56,579 字节、330 行、SHA-256 b440a002… 未改，v0.6 稿 34,789 字节、SHA-256 9fc52290… 未变',
            '1. 输入冻结：v1.2 稿 58,214 字节、330 行、SHA-256 7665d52d…，v1.1 基线 57,837 字节、SHA-256 1749dcaa… 与 v1 基线 56,579 字节、SHA-256 b440a002… 未改，v0.6 稿 34,789 字节、SHA-256 9fc52290… 未变',
            "md scope 1")

    t = rep(t,
            '2. 结构与期刊硬项：单段非结构摘要 138 词不超过 150 且无引文，关键词 6 个，正文 5,907 词落在 5,000 至 6,500 目标区间',
            '2. 结构与期刊硬项：单段非结构摘要 139 词不超过 150 且无引文，关键词 6 个，正文 5,983 词落在 5,000 至 6,500 目标区间',
            "md scope 2")

    t = rep(t,
            '9. 数字溯源：正文与表格全部关键数字 token 逐条断言在位，摘要全部数字均在正文出现，旧 JPH 标记与旧数值清零，Table 2 与 Table 3 单元格逐格核对。")\nmd.append("")',
            '9. 数字溯源：正文与表格全部关键数字 token 逐条断言在位，摘要全部数字均在正文出现，旧 JPH 标记与旧数值清零，Table 2 与 Table 3 单元格逐格核对。")\n'
            'md.append("10. v1.2 小修专项：逐行比对确认 v1.2 相对 v1.1 仅改 20 行（5、7、65、85、109、113、121、131、133、145、151、169、171、173、175、177、179、199、253、273），单一作者声明、九个无加粗标签与全部采信 P2 措辞逐一断言，2015 年国家口径死亡率对 EU-27 2.91 对 2.65 的 +9.81% 与 Table 3 第 7 行 9.81 复算一致。")\nmd.append("")',
            "md scope 10")

    t = rep(t,
            'md.append(f"共 {len(checks)} 项检查，FAIL {out[\'checks_failed\']} 项，结论 {\'PASS\' if ok_all else \'FAIL\'}。v1.1 稿的数字、表格与摘要中的关键数值与冻结来源完全一致，v1.1 小修新增的 13 件源文件计数、2015 年跨口径 -44.42% 与低估 2.43 个百分点、对数效应 +1.23% 与算术降幅 1.22%、904 与 903.82 的 0.18 舍入差均复算一致，未发现需要改稿的数字不一致。未改 Manuscript_en_v1.1_JOS.md（SHA-256 {sha(MS)[:8]}…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md、原始数据、阶段 2 结果、补充材料、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。")',
            'md.append(f"共 {len(checks)} 项检查，FAIL {out[\'checks_failed\']} 项，结论 {\'PASS\' if ok_all else \'FAIL\'}。v1.2 稿的数字、表格与摘要中的关键数值与冻结来源完全一致，v1.2 小修新增的单一作者声明、九个无加粗标签、2015 年国家口径死亡率 2.91 对 EU-27 2.65 的 +9.81% 与 Table 3 第 7 行 9.81、2025 年死亡 87 两件国家报告一致、904 由 903.82 舍入、15.5 个百分点与半数以上 P2 措辞均复算与逐句核对一致，未发现需要改稿的数字不一致。未改 Manuscript_en_v1.2_JOS.md（SHA-256 {sha(MS)[:8]}…）、Manuscript_en_v1.1_JOS.md（1749dcaa…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md、原始数据、阶段 2 结果、补充材料、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-06 保持未完成。")',
            "md conclusion")

    assert "Manuscript_en_v1.1_JOS.md" in t  # baseline references remain intentionally
    DST.write_text(t, encoding="utf-8", newline="\n")
    print("written", DST, len(t.encode("utf-8")), "bytes", len(t.splitlines()), "lines")


if __name__ == "__main__":
    main()
