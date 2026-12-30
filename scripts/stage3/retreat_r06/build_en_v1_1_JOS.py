# -*- coding: utf-8 -*-
"""Build Manuscript_en_v1.1_JOS.md from v1 by applying Gate B v1 P1-1..P1-3 and P2-1..P2-14."""
import hashlib
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
V1 = S3 / "Manuscript_en_v1_JOS.md"
V11 = S3 / "Manuscript_en_v1.1_JOS.md"

V1_SHA = "b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6"

pairs = []

# P1-1 + P2-12: abstract source-file count and non-fatal benchmark
pairs.append((
    "using two annual report editions, ten further official files and Eurostat extracts.",
    "using 13 frozen official files and two Eurostat benchmark extracts.",
    "P1-1 abstract 13 files",
))
pairs.append((
    "Eurostat benchmarks show a 54.88% shortfall against the EU-27 and a reversed fatal picture.",
    "Eurostat non-fatal benchmarks show a 54.88% shortfall against the EU-27 and a reversed fatal picture.",
    "P2-12 abstract non-fatal",
))

# P1-1 + P2-4: L027 enumerate 13 files and cite 2024 report
pairs.append((
    "the 2024 annual report (excerpt in Word and PDF, full Word edition), the SÚIP analytical reports for 2025 and 2024, the 2024 ČSSZ activity report, the ČSSZ statistical indicators for 2024 and for September 2026, the 2024 MPSV sickness-insurance analysis, and the Eurostat ESAW datasets hsw_n2_01, hsw_n2_02 and hsw_mi01 for 2013-2024.",
    "the 2024 annual report (three files: excerpt in Word and PDF, full Word edition; Český statistický úřad and Státní úřad inspekce práce 2025), the SÚIP analytical reports for 2025 and 2024 (two files), the 2024 ČSSZ activity report, the ČSSZ statistical indicators for 2024 and for September 2026 (two files), the 2024 MPSV sickness-insurance analysis, and the Eurostat ESAW datasets hsw_n2_01, hsw_n2_02 and hsw_mi01 for 2013-2024 (three extracts).",
    "P1-1/P2-4 L027 13-file enumeration and 2024 report citation",
))

# P1-3: rounding wording at L073
pairs.append((
    "Because the identity is algebraic, the product of the rounded factors equals the rounded ratio, and no residual term is required.",
    "The identity is exact for unrounded inputs; for the published two-decimal values in 2023 and 2024, the product of the rounded factors equals the rounded ratio within reporting precision.",
    "P1-3 L073 rounding wording",
))

# P2-3: all recomputed rates agree with printed values at L113
pairs.append((
    "Recomputing from the 42,541 more-than-3-day accidents gives 903.82, so the quoted 904 is a more-than-3-day rate.",
    "Recomputing from the 42,541 more-than-3-day accidents gives 903.82, so the quoted 904 is a more-than-3-day rate. Recomputed rates for all years agree with the printed values within rounding precision; the 0.18 difference between 903.82 and the printed 904 reflects rounding of the quoted mean.",
    "P2-3 L113 all published rates rounding sentence",
))

# P2-6: log contribution equivalence at L097
pairs.append((
    "The log decomposition assigns -0.00254 to the numerator, +0.01225 to the denominator and +0.00971 to the net change.",
    "The log decomposition assigns -0.00254 to the numerator, +0.01225 to the denominator and +0.00971 to the net change. The log denominator contribution of +0.01225 corresponds to +1.23% on the exponential scale, the same change as the 1.22% arithmetic fall in insured persons.",
    "P2-6 L097 log effect equivalence",
))

# P2-11: illustrative DPP prorating at L103
pairs.append((
    "Prorating the stock over the half-year after July 2024 assumes linear accrual and gives a denominator of 5,244.3 thousand (+10.06%), a 2024 rate of 835.5 and a change of +11.14%.",
    "Prorating the stock over the half-year after July 2024 in an illustrative linear-accrual scenario gives a denominator of 5,244.3 thousand (+10.06%), a 2024 rate of 835.5 and a change of +11.14%.",
    "P2-11 L103 illustrative linear accrual",
))

# P1-3: rounding wording at L119
pairs.append((
    "The ratio factorises exactly as numerator factor 0.6144 (ESAW A+C-N count 26,113 against 42,500 national more-than-3-day accidents), denominator-scope factor 1.3583 (4,766,900 national insured persons across all sectors against 3,509,387 implied ESAW employed persons in A+C-N) and standardisation factor 0.9096 (676.8 against crude 744.09), with product 0.7591.",
    "The ratio factorises exactly for unrounded inputs as numerator factor 0.6144 (ESAW A+C-N count 26,113 against 42,500 national more-than-3-day accidents), denominator-scope factor 1.3583 (4,766,900 national insured persons across all sectors against 3,509,387 implied ESAW employed persons in A+C-N) and standardisation factor 0.9096 (676.8 against crude 744.09); the rounded factors multiply to 0.7591, within reporting precision of the rounded ratio.",
    "P1-3 L119 rounding wording",
))

# P2-9: 2020 ESAW rate pointer to S4 at L123
pairs.append((
    "From 2015 to 2024 the ESAW standardised rate fell 30.81% (968.02 to 669.81) while the national more-than-3-day rate fell 11.35% (1,012.23 to 897.33), so the gap widened from -4.37% to -25.36% (Supplementary Table S4, Figure 2A).",
    "From 2015 to 2024 the ESAW standardised rate fell 30.81% (968.02 to 669.81) while the national more-than-3-day rate fell 11.35% (1,012.23 to 897.33), so the gap widened from -4.37% to -25.36% (Supplementary Table S4, Figure 2A). In 2020 the national more-than-3-day rate was 864.94 and the ESAW standardised rate 719.81 (Supplementary Table S4).",
    "P2-9 L123 2020 ESAW rate and S4 pointer",
))

# P2-5: 2015 cross-measure values at L129
pairs.append((
    "Comparing the Czech national more-than-3-day rate directly with the EU-27 ESAW standardised rate gives 891.56 against 1,499.97 in 2023 (40.56% below) and 897.33 against 1,464.10 in 2024 (38.71% below), understating the like-for-like gap by 14.32 and 15.54 percentage points respectively.",
    "Comparing the Czech national more-than-3-day rate directly with the EU-27 ESAW standardised rate gives 1,012.23 against 1,821.24 in 2015 (44.42% below), 891.56 against 1,499.97 in 2023 (40.56% below) and 897.33 against 1,464.10 in 2024 (38.71% below), understating the like-for-like gap by 2.43, 14.32 and 15.54 percentage points respectively.",
    "P2-5 L129 2015 cross-measure values",
))

# P2-13: fatal benchmark wording at L131
pairs.append((
    "The fatal benchmark reverses in the other direction.",
    "The fatal benchmark reverses the non-fatal pattern.",
    "P2-13 L131 fatal benchmark wording",
))

# P1-2 + P2-5 sync in main findings L145
pairs.append((
    "The 2023 ESAW standardised non-fatal rate of 676.8 is 24.09% below the national more-than-3-day rate through three multiplicative factors (0.6144, 1.3583 and 0.9096), while ESAW fatal rates run 25.93% higher than the national fatal rate.",
    "The 2023 ESAW standardised non-fatal rate of 676.8 is 24.09% below the national more-than-3-day rate through three multiplicative factors (0.6144, 1.3583 based on the implied ESAW employed-person denominator, and 0.9096), while ESAW fatal rates run 25.93% higher than the national fatal rate.",
    "P1-2 L145 implied ESAW denominator qualifier",
))
pairs.append((
    "The cross-measure comparison of the national rate with the EU-27 ESAW rate understates the like-for-like gap by 14.32 and 15.54 percentage points.",
    "The cross-measure comparison of the national rate with the EU-27 ESAW rate understates the like-for-like gap by 2.43, 14.32 and 15.54 percentage points in 2015, 2023 and 2024.",
    "P2-5 L145 2015 gap sync",
))

# P2-8: subject of transfers sentence at L153
pairs.append((
    "The audit framework transfers to other insurance-based official statistics that publish aggregate tables across overlapping editions and an international indicator.",
    "The audit framework transfers to other producers of official statistics that publish aggregate tables from insurance-based registers across overlapping editions and an international indicator.",
    "P2-8 L153 subject wording",
))

# P1-2 + P1-3 sync in Conclusions L165
pairs.append((
    "The national-ESAW ratio is an exact product of numerator scope, denominator scope and standardisation, and the direction of the fatal comparison differs from the non-fatal comparison;",
    "The national-ESAW ratio factorises into numerator scope, denominator scope based on the implied ESAW employed-person denominator, and standardisation, with rounded factors multiplying to the rounded ratio within reporting precision, and the direction of the fatal comparison differs from the non-fatal comparison;",
    "P1-2/P1-3 L165 conclusions sync",
))

# P2-1: Table 2 Panel A row name
pairs.append((
    "| Counterfactual 2025 rate with 2024 accidents | | | 930.9 |",
    "| Counterfactual rate with 2024 accidents and 2025 insured persons | | | 930.9 |",
    "P2-1 Table 2 row rename",
))

# P2-10: remove bold on Panel and Figure labels
for old, new, tag in [
    ("**Panel A. Decomposition of the 2024-2025 rate change**", "Panel A. Decomposition of the 2024-2025 rate change", "P2-10 Panel A T2 unbold"),
    ("**Panel B. Sensitivity checks**", "Panel B. Sensitivity checks", "P2-10 Panel B T2 unbold"),
    ("**Panel A. ESAW standardised incidence rates per 100,000, EU-27 and comparator countries**", "Panel A. ESAW standardised incidence rates per 100,000, EU-27 and comparator countries", "P2-10 Panel A T3 unbold"),
    ("**Panel B. Derived benchmark quantities**", "Panel B. Derived benchmark quantities", "P2-10 Panel B T3 unbold"),
    ("**Panel C. Implied ESAW employed persons and Labour Force Survey employment, NACE A+C-N, Czechia**", "Panel C. Implied ESAW employed persons and Labour Force Survey employment, NACE A+C-N, Czechia", "P2-10 Panel C T3 unbold"),
    ("**Figure 1. Czech work accident rates, insured persons and the 2024-2025 decomposition, 2015-2025.**", "Figure 1. Czech work accident rates, insured persons and the 2024-2025 decomposition, 2015-2025.", "P2-10 Figure 1 unbold"),
    ("**Figure 2. Czech national rates and ESAW standardised measures, 2015-2024.**", "Figure 2. Czech national rates and ESAW standardised measures, 2015-2024.", "P2-10 Figure 2 unbold"),
]:
    pairs.append((old, new, tag))

# P2-5: Table 3 Panel B 2015 values
pairs.append((
    "| Czech national more-than-3-day rate vs EU-27 ESAW rate (%) | n/a | -40.56 | -38.71 |",
    "| Czech national more-than-3-day rate vs EU-27 ESAW rate (%) | -44.42 | -40.56 | -38.71 |",
    "P2-5 Table 3 row 3 2015 value",
))
pairs.append((
    "| Cross-measure understatement of the gap (percentage points) | n/a | 14.32 | 15.54 |",
    "| Cross-measure understatement of the gap (percentage points) | 2.43 | 14.32 | 15.54 |",
    "P2-5 Table 3 row 4 2015 value",
))

# P2-2 + P2-14: Table 3 note
pairs.append((
    "Panel B percentages in the first and sixth rows are gaps against the EU-27 standardised rate.",
    "In Panel B, the first and fifth rows are ratios, the second and sixth rows are gaps against the EU-27 standardised rate, the third and seventh rows are gaps of the national rate against the EU-27 ESAW rate, and the fourth row is the cross-measure understatement in percentage points (Subsection 4.7).",
    "P2-2/P2-14 Table 3 note",
))

# P2-1 consistency in Figure 1 legend
pairs.append((
    "the counterfactual 2025 rate with the 2024 insured count (917.2) and the counterfactual 2025 rate with the 2024 accident count (930.9), per 100,000.",
    "the counterfactual 2025 rate with the 2024 insured count (917.2) and the counterfactual rate with the 2024 accident count and the 2025 insured count (930.9), per 100,000.",
    "P2-1 Figure 1 legend counterfactual wording",
))

# P2-7: move References to end (after Supplementary material)
def move_references(text: str) -> str:
    refs_start = text.index("## References")
    tables_start = text.index("## Tables")
    assert refs_start < tables_start
    refs_block = text[refs_start:tables_start].rstrip("\n")
    body = text[:refs_start] + text[tables_start:]
    body = body.rstrip("\n")
    return body + "\n\n" + refs_block + "\n"


def main():
    raw = V1.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == V1_SHA, "v1 manuscript hash changed"
    t = raw.decode("utf-8")
    n = len(t)

    for old, new, tag in pairs:
        c = t.count(old)
        assert c == 1, f"{tag}: expected 1 occurrence, found {c}"
        t = t.replace(old, new, 1)

    t = move_references(t)
    V11.write_text(t, encoding="utf-8", newline="\n")
    b = V11.read_bytes()
    print("v1.1 written:", len(b), "bytes", len(t.splitlines()), "lines")
    print("sha256:", hashlib.sha256(b).hexdigest())

    # recompute word counts (same regex as verify script)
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
    m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords:\*\* ([^\n]+)", t, re.S)
    abstract = m.group(1).strip()
    print("abstract words:", len(abstract.split()))
    print("section words:", wc, "main total:", sum(wc.values()))
    assert len(abstract.split()) <= 150
    assert 5000 <= sum(wc.values()) <= 6500
    assert "## References" in t and t.index("## References") > t.index("### Supplementary material")
    assert "**Panel" not in t and "**Figure" not in t


if __name__ == "__main__":
    main()
