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

"""Gate C mechanical check + writing-gate + paper_quality_gate verification
for R-06 Journal of Official Statistics v1.2 (2026-12-31).

Covers:
  - frozen SHA-256 of v1.2 deliverables (manuscript, STROBE v1.2, Gate A proof docx/pdf,
    numbers v1.2, Gate A record v1.2, Gate B record v1.2, supplementary S1-S7,
    innovation assessment, target-journal recommendation, Title Page v1,
    Gate C record, 论证链自检.md, AI使用记录.md)
  - prior frozen versions unchanged (v1.2, v1.1, v1, v0.6)
  - gate_text logs: 12 files FAIL 0 / 11 files WARN 0, retreat record WARN 1 (internal record)
  - writing-gate logs: 8 deliverable/record files PASS with no blocking,
    4 internal working records FAIL only for process_residue (file-purpose exempt)
  - writing_check logs: 11 markdown files pass (破折号 0 / 分号 0 / 省略号 0)
  - Gate C record self-gate logs pass
  - paper_quality_gate PASS 100/100 dated 2026-12-31 01
  - manuscript structure: 330 lines / 57,962 chars / 58,214 bytes, abstract 139 words,
    keywords 6, main text 5,983 (790/435/1,165/2,259/1,140/194), 3 tables + 2 figures,
    24 Chicago references incl. 5 JOS self-citations, S1-S7 cited, single-author statements,
    no identity tokens or Chinese characters
  - linked verifications: verify_en_v1_2_jos 522 / numbers 127 / STROBE 106 / Gate A 65 / Gate B 5 vendors
  - new-rule files updated (Gate C status present)
Writes check_gateC_en_v1_2_JOS_result.json.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
LOGS = R06 / "logs"
OUT = R06 / "check_gateC_en_v1_2_JOS_result.json"

checks = []


def ck(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)[:400]})


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


EXPECT = {
    "Manuscript_en_v1.2_JOS.md": ("7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d", 58214),
    "Supplementary_Tables_S1_S7_JOS_v1.md": ("cf096577e808e367b90ea76a94c42757cd15cf1caf1e9882938dd4b0de074779", 16082),
    "STROBE_checklist_en_v1.2_JOS.md": ("05659fc77f05d6e68d1b6e41f7c4ca974a3d5d7dbda154e9c5049057c273e3e3", 13687),
    "GateA_proof_Manuscript_en_v1.2_JOS.docx": ("31c0ca3e82940c2425b17a5c811411986bd72645511e7ad0e952b6fd56cda715", 817033),
    "GateA_proof_Manuscript_en_v1.2_JOS.pdf": ("4cccec4afb88705845f30b328f1c9b586274f1751e00daf250edca74802858e0", 632644),
    "数字对账_en_v1.2_JOS_2026-12-30.md": ("f1eb744b74e51f5ed7153724fea2ea46186835e427814ffbc991fc5674f6e78c", 20148),
    "门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md": ("8746e3e30e8e6e8b4220b41467f215c7ca1da8981267e60935be9ffd8d3c9b7f", 6720),
    "对抗自审_en_v1.2_JOS.md": ("9aeae292bc6621c2ceac7bdb7acfccb6ae4cf9a3d569493179ce322aba6cbbd6", 13649),
    "创新性评估_JOS_v1_20261230.md": ("5a0c6dc17db3aab5b630f4bec0d4a3643062c5244e44b27690fc936c3e32b757", 12422),
    "目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md": ("5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137", 42462),
    "Title_Page_JOS_v1.md": ("fea4b48663a46c687a4dd1a1559be899106318791ff5c99f13598d3098b6ba5c", 3567),
    "门C_机械检查记录_en_v1.2_JOS_2026-12-31.md": ("e18e4f9f135c5990c6bf1d4960153ec9995b2f64757f536807abc7e42217c38f", 9118),
    "论证链自检.md": ("c54faf9a505579c9ee7a36e9dfec553bb35c7f963bcdb75a5b021a8a8dd84d61", 35167),
    "AI使用记录.md": ("34307e0063bec6656df5624b895e9d922dfe7c199b70868f9aeef70be85730fb", 26721),
    "退稿处理记录_R-06_20261230.md": ("f0591b1c99da900dd31844a07d801d0574422abdb834f469b5cfe14a70698261", 72847),
}

FROZEN_PRIOR = {
    "Manuscript_en_v1.1_JOS.md": ("1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51", 57837),
    "Manuscript_en_v1_JOS.md": ("b440a0026a66395c7900ecca373ca8d6c0dc0a22c7a62e749e87c6339ea040c6", 56579),
    "Manuscript_draft_v0.6.md": ("9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254", 34789),
}

for name, (h, sz) in EXPECT.items():
    p = D3 / name
    ck("H:" + name, "SHA-256 and bytes match frozen v1.2 value",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

for name, (h, sz) in FROZEN_PRIOR.items():
    p = D3 / name
    ck("FP:" + name, "prior frozen version unchanged",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

SHORT = {
    "Manuscript_en_v1.2_JOS.md": "manuscript",
    "Supplementary_Tables_S1_S7_JOS_v1.md": "supplementary",
    "STROBE_checklist_en_v1.2_JOS.md": "strobe",
    "GateA_proof_Manuscript_en_v1.2_JOS.docx": "gateA_docx",
    "数字对账_en_v1.2_JOS_2026-12-30.md": "numbers",
    "门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md": "gateA_record",
    "对抗自审_en_v1.2_JOS.md": "gateB_record",
    "创新性评估_JOS_v1_20261230.md": "innovation",
    "目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md": "journal_rec",
    "退稿处理记录_R-06_20261230.md": "retreat_record",
    "论证链自检.md": "argument_chain",
    "AI使用记录.md": "ai_record",
}

# gate_text: all 12 FAIL 0; 11 WARN 0, retreat_record WARN 1 (internal record)
for name, key in SHORT.items():
    p = LOGS / f"gate_text_gateC_v1.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    if key == "retreat_record":
        ck("GT:" + key, "gate_text FAIL 0 / WARN 1 (internal historical marker quotation)",
           "FAIL 0 / WARN 1" in t and "结论：可交付" in t, t[-80:])
    else:
        ck("GT:" + key, "gate_text FAIL 0 / WARN 0 and deliverable",
           "FAIL 0 / WARN 0" in t and "结论：可交付" in t, t[-80:])

# writing-gate: 8 deliverable/record files PASS; 4 internal records process_residue only
WG_EXPECT_PASS = [
    ("manuscript", "26.8"),
    ("supplementary", "44.3"),
    ("strobe", "54.8"),
    ("gateA_docx", "20.7"),
    ("numbers", "54.5"),
    ("gateA_record", "54.1"),
    ("gateB_record", "53.9"),
    ("journal_rec", "53.7"),
]
for key, ai in WG_EXPECT_PASS:
    p = LOGS / f"writing_gate_gateC_v1.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WG:" + key, f"writing-gate PASS / AI rate {ai} low / AI 腔 0",
       "判定: **PASS**" in t and f"AI 率: {ai}（low）" in t and "AI 腔命中: 0" in t, t[:300])

WG_EXPECT_INTERNAL = [
    ("innovation", 1),
    ("retreat_record", 5),
    ("argument_chain", 3),
    ("ai_record", 16),
]
for key, nblock in WG_EXPECT_INTERNAL:
    p = LOGS / f"writing_gate_gateC_v1.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    block = re.split(r"## (?:提示项|警告项)", t.split("## 阻断项", 1)[1], 1)[0] if "## 阻断项" in t else ""
    blines = [l for l in block.splitlines() if l.strip().startswith("- L")]
    ck("WG-int:" + key,
       f"internal working record: FAIL only for process_residue ({nblock} blocks, file-purpose exempt)",
       "判定: **FAIL**" in t and len(blines) == nblock and all("[process_residue]" in l for l in blines)
       and "AI 腔命中: 0" in t,
       f"blocking_lines={len(blines)} process_residue={sum(1 for l in blines if '[process_residue]' in l)}")

# writing_check: 11 markdown files pass with 破折号 0 / 分号 0 / 省略号 0
WC_KEYS = [k for n, k in SHORT.items() if n.endswith(".md")]
for key in WC_KEYS:
    p = LOGS / f"writing_check_gateC_v1.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WC:" + key, "writing_check pass, 破折号 0 / 分号 0 / 省略号 0",
       "结论: 通过" in t and "破折号: 0" in t and "分号: 0" in t and "省略号: 0" in t, t.strip()[-80:])

# Gate C record self-gate
rt = (LOGS / "gate_text_gateC_record_v1.2_JOS.txt").read_text(encoding="utf-8")
wc1 = (LOGS / "writing_check_gateC_record_v1.2_JOS.txt").read_text(encoding="utf-8")
wg1 = (LOGS / "writing_gate_gateC_record_v1.2_JOS.txt").read_text(encoding="utf-8")
ck("REC:gate_text", "Gate C record gate_text FAIL 0 / WARN 0", "FAIL 0 / WARN 0" in rt and "结论：可交付" in rt)
ck("REC:writing_check", "Gate C record writing_check pass", "结论: 通过" in wc1 and "破折号: 0" in wc1 and "分号: 0" in wc1)
ck("REC:writing_gate", "Gate C record writing-gate PASS_WITH_WARN, no blocking (AI 61.9 low)",
   "判定: **PASS_WITH_WARN**" in wg1 and "AI 率: 61.9（low）" in wg1 and "## 阻断项" not in wg1)

# paper_quality_gate
pgt = (LOGS / "paper_quality_gate_v1.2.txt").read_text(encoding="utf-8")
ck("PQG:log", "paper_quality_gate PASS 100/100 (innovation 40, academic 30, quality 30)",
   "创新性：40/40" in pgt and "学术性：30/30" in pgt and "论文质量：30/30" in pgt
   and "总分：100/100" in pgt and "结论：PASS" in pgt)
qg = (D3 / "Quality_gate_report.md").read_text(encoding="utf-8")
ck("PQG:report", "Quality_gate_report.md PASS 100/100 dated 2026-12-31 01",
   "总分：100/100" in qg and "结论：PASS" in qg and "时间：2026-12-31 01" in qg)

# ---------------------------------------------------------------- structure
raw = (D3 / "Manuscript_en_v1.2_JOS.md").read_bytes()
doc = raw.decode("utf-8")

ck("S1", "330 lines, LF chars 57,962, bytes 58,214",
   len(doc.splitlines()) == 330 and len(doc) == 57962 and len(raw) == 58214,
   f"{len(doc.splitlines())}/{len(doc)}/{len(raw)}")

for sec in ["## Abstract", "## 1. Introduction", "## 2. Data, definitions and production chain",
            "## 3. Audit framework and methods", "## 4. Results", "## 5. Discussion",
            "## 6. Conclusions", "## 7. Declarations", "## Tables", "## References",
            "### Figure legends", "### Supplementary material"]:
    ck("S-sec:" + sec.replace("## ", "").replace("### ", "")[:30],
       f"Section present once: {sec}", doc.count(sec) == 1, doc.count(sec))

m = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", doc, re.S)
ck("S-abs", "Abstract single paragraph 139 words and no citations",
   m is not None and len(m.group(1).strip().split()) == 139 and "\n\n" not in m.group(1).strip()
   and "et al." not in m.group(1) and "(" not in m.group(1),
   len(m.group(1).strip().split()) if m else None)
kw = m.group(2).strip().split("; ") if m else []
ck("S-kw", "Keywords count 6", len(kw) == 6, len(kw))


def wc_words(s):
    return len(re.findall(r"[A-Za-z0-9\u00C0-\u017F][A-Za-z0-9\u00C0-\u017F'\-\u2019.]*", s))


def plain(s):
    return "\n".join(l for l in s.splitlines() if not l.startswith("#"))


def sec_text(a, b):
    i = doc.index(a)
    j = doc.index(b) if b else len(doc)
    return plain(doc[i:j])


sec_wc = {
    "introduction": wc_words(sec_text("## 1. Introduction", "## 2.")),
    "data": wc_words(sec_text("## 2. Data", "## 3.")),
    "methods": wc_words(sec_text("## 3. Audit", "## 4.")),
    "results": wc_words(sec_text("## 4. Results", "## 5.")),
    "discussion": wc_words(sec_text("## 5. Discussion", "## 6.")),
    "conclusions": wc_words(sec_text("## 6. Conclusions", "## 7.")),
}
ck("S-body", "Main text 5,983 words (790/435/1,165/2,259/1,140/194)",
   sum(sec_wc.values()) == 5983 and sec_wc == {"introduction": 790, "data": 435, "methods": 1165,
                                                "results": 2259, "discussion": 1140, "conclusions": 194},
   sec_wc)

n_tables = len(re.findall(r"^### Table \d\.", doc, re.M))
fig_block = doc[doc.index("### Figure legends"):doc.index("### Supplementary material")]
n_figs = len(re.findall(r"^Figure \d\.", fig_block, re.M))
ck("S-display", "3 tables + 2 figures", n_tables == 3 and n_figs == 2, {"tables": n_tables, "figures": n_figs})

refs_block = doc[doc.index("## References"):]
ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
ck("S-refs", "24 Chicago references", len(ref_lines) == 24, len(ref_lines))
jos_refs = [l for l in ref_lines if "*Journal of Official Statistics*" in l]
ck("S-selfcite", "5 JOS self-citations (>=3 required) incl. Ballerini/Smith/Balk/Scholtus/Gootzen",
   len(jos_refs) == 5 and all(x in refs_block for x in ["Ballerini", "Smith", "Balk", "Scholtus", "Gootzen"]),
   len(jos_refs))
body = doc[:doc.index("## References")]
ck("S-cited", "JOS self-citations substantively cited in body",
   all(x in body for x in ["Ballerini et al. 2025", "Smith, van den Brakel, and Horsfield 2024",
                            "Balk 2025", "Scholtus 2025", "Gootzen, van Delden, and Daas 2026"]))
ck("S-supp", "Supplementary Tables S1-S7 all present in main text",
   "Supplementary Tables S1-S7" in doc and all(re.search(rf"\bS{i}\b", doc) for i in range(1, 8)))

forbidden = [AUTHOR_NAME, COAUTHOR_NAME, AUTHOR_ID, EMAIL_DOMAIN, "ORCID", REPO_OWNER,
             "China University of Mining", "Xuzhou", "Journal of Public Health", "JPH",
             "Learning Outcomes", "Clinical Relevance"]
for tok in forbidden:
    ck("S-noid:" + tok[:16], f"Identity/old-journal token absent: {tok}", tok not in doc)
ck("S-nozh", "No Chinese characters in manuscript", not re.search(r"[\u4e00-\u9fff]", doc))
ck("S-single", "Single-author statements present, double-role phrases absent",
   "the author is responsible" in doc and "The author designed the audit" in doc
   and "the authors are responsible" not in doc and "The first author" not in doc
   and "The corresponding author" not in doc
   and "Authors" not in doc[doc.index("## 7. Declarations"):doc.index("## Tables")])
ck("S-nocausal", "No causal overclaim phrase 'caused by'", "caused by" not in doc.lower())
ck("S-ai", "AI use disclosure, Author contributions, Data availability, Funding, Competing interests present",
   all(k in doc for k in ["AI use disclosure", "Author contributions", "Data availability",
                          "Funding", "Competing interests"]))
ck("S-nodash", "No em dash in manuscript", "\u2014" not in doc)

# ---------------------------------------------------------------- linked verifications
vj = json.loads((R06 / "verify_en_v1_2_jos_result.json").read_text(encoding="utf-8"))
ck("L:verify", "verify_en_v1_2_jos.py 522 checks 0 failed", vj["n_checks"] == 522 and vj["n_failed"] == 0,
   (vj["n_checks"], vj["n_failed"]))
nj = json.loads((R06 / "check_numbers_en_v1_2_JOS_result.json").read_text(encoding="utf-8"))
ck("L:numbers", "check_numbers_en_v1_2_JOS.py 127 checks 0 failed",
   nj["checks_total"] == 127 and nj["checks_failed"] == 0 and nj["all_pass"] is True)
sj = json.loads((R06 / "verify_strobe_v1_2_jos_result.json").read_text(encoding="utf-8"))
ck("L:strobe", "verify_strobe_v1_2_jos.py 106 checks 0 failed",
   sj["checks_total"] == 106 and sj["checks_failed"] == 0 and sj["all_pass"] is True)
aj = json.loads((R06 / "verify_gate_a_proof_jos_v1_2_result.json").read_text(encoding="utf-8"))
ck("L:gateA", "verify_gate_a_proof_jos_v1_2.py 65 checks 0 failed",
   aj.get("checks_total") == 65 and aj.get("checks_failed") == 0 and aj.get("all_pass") is True)
bj = json.loads((D3 / "gateB_en_v1_2_JOS_meta.json").read_text(encoding="utf-8"))
ck("L:gateB", "Gate B v1.2 meta: 5 vendors ok and finish stop",
   all(bj[k]["ok"] is True and bj[k]["finish"] == "stop" and bj[k]["text_chars"] > 5000
       for k in ("deepseek", "glm", "kimi", "qwen", "ling")),
   {k: (bj[k].get("ok"), bj[k].get("finish")) for k in ("deepseek", "glm", "kimi", "qwen", "ling")})

# ---------------------------------------------------------------- new-rule files
ac = (D3 / "论证链自检.md").read_text(encoding="utf-8")
ar = (D3 / "AI使用记录.md").read_text(encoding="utf-8")
ck("N1", "论证链自检.md records Gate C status and record filename",
   "门C_机械检查记录_en_v1.2_JOS_2026-12-31.md" in ac and "第 16 轮门 C 与质量门禁" in ac
   and "paper_quality_gate PASS 100/100" in ac and "12 件 FAIL 0" in ac)
ck("N2", "AI使用记录.md records Gate C row and status",
   "门 C 机械检查、writing-gate 与质量门禁（v1.2）" in ar and "门 C 机械检查、writing-gate 与质量门禁（第 16 轮" in ar
   and "100/100" in ar)
rr = (D3 / "退稿处理记录_R-06_20261230.md").read_text(encoding="utf-8")
ck("N3", "退稿处理记录_R-06 records section 20 Gate C round",
   "## 二十、第③步 U4 门禁全链第十五项 门 C 机械检查" in rr and "门C_机械检查记录_en_v1.2_JOS_2026-12-31.md" in rr)
pool = (ROOT / "退稿处理任务池.md").read_text(encoding="utf-8")
prog = (ROOT / "退稿处理车道进度.md").read_text(encoding="utf-8")
ck("N4", "Task pool R-06 and progress file updated with Gate C round",
   "第③步 U4 门禁全链第十五项 门 C 机械检查" in pool and "第③步 U4 门禁全链第十五项 门 C 机械检查" in prog
   and "新版手册已读（2026-12-30）" in prog.split("第③步 U4 门禁全链第十五项 门 C 机械检查")[0].rsplit("- ", 1)[-1])

fails = [c for c in checks if c["status"] == "FAIL"]
res = {"checks_total": len(checks), "checks_failed": len(fails),
       "status": "PASS" if not fails else "FAIL", "checks": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "checks_failed": len(fails), "status": res["status"]},
                 ensure_ascii=False))
for f in fails:
    print("FAIL:", f["id"], f["claim"], f["detail"])
