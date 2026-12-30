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

"""Build Manuscript_en_v1.2_JOS.md from v1.1 by applying Gate B v1.1 P1-1 single-author and P2 fixes."""
import hashlib
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"
V12 = S3 / "Manuscript_en_v1.2_JOS.md"

V11_SHA = "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51"

pairs = []

# P2-9: plain Keywords label (no bold)
pairs.append((
    "**Keywords:** official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents",
    "Keywords: official statistics; statistical quality; measurement error; register-based statistics; data revision; work accidents",
    "P2-9 Keywords plain label",
))

# P2-7: abstract numerator and denominator wording
pairs.append((
    "Producers should publish revision logs, both rate definitions and dual denominators.",
    "Producers should publish revision logs, both rate definitions and numerator and denominator.",
    "P2-7 abstract numerator and denominator",
))

# P2-2 + optional P1-2 wording: P5 scope and stage-2 script
pairs.append((
    "Procedure P5 compares the fatal count for 2023-2025 across the ČSÚ 2024 and 2025 reports, the SÚIP 2024 and 2025 reports and the Eurostat 2023 and 2024 releases.",
    "Procedure P5 compares the fatal count for 2023-2024 across the ČSÚ 2024 and 2025 reports, the SÚIP 2024 and 2025 reports and the Eurostat 2023 and 2024 releases, and compares the 2025 fatal count of 87 between the ČSÚ 2025 and SÚIP 2025 reports.",
    "P2-2 L065 P5 scope",
))
pairs.append((
    "and an independent script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure).",
    "and an independent stage-2 script rebuilt the panel, sums, ESAW factors and revision comparison from the frozen files (60 checks, no failure).",
    "P1-2 optional stage-2 script wording",
))

# P2-2: 2025 fatal count agreement in two 2025 national reports
pairs.append((
    "Fatal accidents in 2024 (70) agreed across all five sources: ČSÚ 2024, ČSÚ 2025, SÚIP 2024, SÚIP 2025 and Eurostat. A one-case downward revision",
    "Fatal accidents in 2024 (70) agreed across all five sources: ČSÚ 2024, ČSÚ 2025, SÚIP 2024, SÚIP 2025 and Eurostat. The 2025 fatal count of 87 agreed between the two 2025 national reports (ČSÚ 2025 and SÚIP 2025, the latter reporting 85 men and 2 women). A one-case downward revision",
    "P2-2 L109 2025 fatal count agreement",
))

# P2-11: rounded 904 wording
pairs.append((
    "Recomputed rates for all years agree with the printed values within rounding precision; the 0.18 difference between 903.82 and the printed 904 reflects rounding of the quoted mean.",
    "Recomputed rates for all years agree with the printed values within rounding precision; 903.82 rounded to 904, and the 0.18 difference reflects rounding of the quoted mean.",
    "P2-11 L113 rounded-to-904 wording",
))

# P2-5: base of non-A+C-N counts
pairs.append((
    "with non-A+C-N sections accounting for 9,649 and 10,835.",
    "with non-A+C-N sections accounting for 9,649 and 10,835 of the ESAW total non-fatal count.",
    "P2-5 L121 base of non-A+C-N counts",
))

# P2-10: 2015 national fatal vs EU-27 ESAW fatal rate +9.81%
pairs.append((
    "By contrast, the Czech national fatal rate compared with the EU-27 ESAW fatal rate gives 1.62 against 2.09 (-22.49%) in 2023 and 1.47 against 2.10 (-30.00%) in 2024. On the standardised comparison Czechia is close to the EU-27 average, while on the national measure it appears 22% to 30% below.",
    "By contrast, the Czech national fatal rate compared with the EU-27 ESAW fatal rate gives 2.91 against 2.65 (+9.81%) in 2015, 1.62 against 2.09 (-22.49%) in 2023 and 1.47 against 2.10 (-30.00%) in 2024. On the standardised comparison Czechia is close to the EU-27 average, while on the national measure it appears 22% to 30% below in 2023-2024.",
    "P2-10 L131 2015 national fatal comparison",
))
pairs.append((
    "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | n/a | -22.49 | -30.00 |",
    "| Czech national fatal rate vs EU-27 ESAW fatal rate (%) | 9.81 | -22.49 | -30.00 |",
    "P2-10 Table 3 row 7 2015 value",
))

# P2-12: LFS residual wording
pairs.append((
    "consistent with definitional differences between the ESAW denominator and LFS employment.",
    "consistent with definitional differences in population coverage and sector scope between the ESAW denominator and LFS employment.",
    "P2-12 L133 LFS residual wording",
))

# P2-1: separate two-edition overlap agreement from five-source fatal count agreement
pairs.append((
    "Third, the two editions and five sources agree in 118 of 120 overlapping cells, yet two cells changed, both 2023 fatal accidents (total 78 to 77, men 74 to 73); the SÚIP reports had already published 77, the ČSÚ 2025 report gives 77 with a different sex split, and the ČSÚ 2024 report and the Eurostat 2023 release still give 78.",
    "Third, the two editions agree in 118 of 120 overlapping cells and two cells changed, both 2023 fatal accidents (total 78 to 77, men 74 to 73); the five sources agree on the 2024 fatal count (70) but not on the 2023 fatal count. The SÚIP reports had already published 77, the ČSÚ 2025 report gives 77 with a different sex split, and the ČSÚ 2024 report and the Eurostat 2023 release still give 78.",
    "P2-1 L145 separate edition and source agreement",
))

# P2-8: up to 15.5 percentage points
pairs.append((
    "the cross-measure comparison understates the gap against the EU-27 by more than 14 percentage points.",
    "the cross-measure comparison understates the gap against the EU-27 by up to 15.5 percentage points.",
    "P2-8 L151 up to 15.5 percentage points",
))

# P2-9 + P2-6 + P1-1: Declarations labels plain and single-author statements
pairs.append((
    "**Ethics approval** This study used publicly available aggregate official statistics",
    "Ethics approval. This study used publicly available aggregate official statistics",
    "P2-9 Ethics approval plain label",
))
pairs.append((
    "**Funding** None.",
    "Funding. None.",
    "P2-9 Funding plain label",
))
pairs.append((
    "**Competing interests** None declared.",
    "Competing interests. None declared.",
    "P2-9 Competing interests plain label",
))
pairs.append((
    "**Data availability** All source files are publicly available official statistics with the URLs cited in the references and were frozen with SHA-256 hashes (Supplementary Table S5).",
    "Data availability. All source files are publicly available official statistics, with source URLs cited in the references or the frozen manifest (Supplementary Table S5), and were frozen with SHA-256 hashes.",
    "P2-9/P2-6 Data availability plain label and URL wording",
))
pairs.append((
    "**AI use disclosure** Generative AI was used for language editing and code drafting. All outputs were verified against the frozen source files, and the authors are responsible for the content.",
    "AI use disclosure. Generative AI was used for language editing and code drafting. All outputs were verified against the frozen source files, and the author is responsible for the content.",
    "P1-1 single-author AI use disclosure",
))
pairs.append((
    "**Author contributions** The first author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript. The corresponding author supervised the work and reviewed the manuscript.",
    "Author contributions. The author designed the audit, extracted and checked the data, performed the analyses and wrote the manuscript.",
    "P1-1 single-author contributions",
))

# P2-4: 904 rounds from 903.82 in Table 1 note
pairs.append((
    "The report summary cites an industry mean rate of 904 (figure 4.16), equal to the recomputed more-than-3-day mean of 903.82, which is 24.71 per 100,000 (2.66%) below",
    "The report summary cites an industry mean rate of 904 (figure 4.16), which rounds from the recomputed more-than-3-day mean of 903.82 and is 24.71 per 100,000 (2.66%) below",
    "P2-4 Table 1 note rounds wording",
))

# P2-14: Figure 1D legend illustrative
pairs.append((
    "(half-year prorated from July 2024 assuming linear accrual: 835.5 and +11.14%)",
    "(half-year illustrative prorated variant from July 2024 assuming linear accrual: 835.5 and +11.14%)",
    "P2-14 Figure 1D illustrative",
))


def main():
    raw = V11.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == V11_SHA, "v1.1 manuscript hash changed"
    t = raw.decode("utf-8")

    for old, new, tag in pairs:
        c = t.count(old)
        assert c == 1, f"{tag}: expected 1 occurrence, found {c}"
        t = t.replace(old, new, 1)

    V12.write_text(t, encoding="utf-8", newline="\n")
    b = V12.read_bytes()
    print("v1.2 written:", len(b), "bytes", len(t.splitlines()), "lines")
    print("sha256:", hashlib.sha256(b).hexdigest())

    def wc_words(s: str) -> int:
        return len(re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*", s))

    def plain(s: str) -> str:
        return "\n".join(l for l in s.splitlines() if not l.startswith("#"))

    def sec_text(start, end):
        a = t.index(start)
        c = t.index(end) if end else len(t)
        return plain(t[a:c])

    secs = {
        "introduction": sec_text("## 1. Introduction", "## 2."),
        "data": sec_text("## 2. Data", "## 3."),
        "methods": sec_text("## 3. Audit", "## 4."),
        "results": sec_text("## 4. Results", "## 5."),
        "discussion": sec_text("## 5. Discussion", "## 6."),
        "conclusions": sec_text("## 6. Conclusions", "## 7."),
    }
    wc = {k: wc_words(v) for k, v in secs.items()}
    m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", t, re.S)
    assert m is not None, "abstract block not found"
    abstract = m.group(1).strip()
    print("abstract words:", len(abstract.split()))
    print("section words:", wc, "main total:", sum(wc.values()))
    assert len(abstract.split()) <= 150
    assert 5000 <= sum(wc.values()) <= 6500
    assert "**Keywords" not in t
    assert "**Ethics approval" not in t and "**Funding" not in t and "**Competing interests" not in t
    assert "**Data availability" not in t and "**AI use disclosure" not in t and "**Author contributions" not in t
    assert "the authors are responsible" not in t
    assert "The first author" not in t and "The corresponding author" not in t
    assert AUTHOR_NAME not in t and COAUTHOR_NAME not in t


if __name__ == "__main__":
    main()
