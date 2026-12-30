# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the JOS v1 documents (R-06)."""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
S3 = BASE / "阶段3-B-捷克工作事故统计测量审计"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

docs = [
    ("manuscript_v1_jos", S3 / "Manuscript_en_v1_JOS.md"),
    ("title_page_v1_jos", S3 / "Title_Page_JOS_v1.md"),
    ("supplementary_s1_s7_jos", S3 / "Supplementary_Tables_S1_S7_JOS_v1.md"),
    ("innovation_jos_v1", S3 / "创新性评估_JOS_v1_20261230.md"),
    ("argument_chain_selfcheck", S3 / "论证链自检.md"),
    ("ai_use_record", S3 / "AI使用记录.md"),
    ("external_benchmark_md", HERE / "external_benchmark_r06.md"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


out = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
all_pass = True
for tag, path in docs:
    if not path.exists():
        print(tag, "MISSING", path)
        all_pass = False
        continue
    wc = run([PY, WRITING_CHECK, str(path)])
    gt = run([PY, GATE_TEXT, str(path), "--json"])
    wg = run([PY, WRITING_GATE, str(path), "--json"])
    try:
        gt_json = json.loads(gt["stdout"])
    except Exception:
        gt_json = None
    try:
        wg_json = json.loads(wg["stdout"])
    except Exception:
        wg_json = None
    wg_item = wg_json[0] if isinstance(wg_json, list) and wg_json else (wg_json or {})
    wg_summary = {
        "level": wg_item.get("level"),
        "ai": wg_item.get("ai"),
        "blocking": wg_item.get("blocking"),
        "warnings": wg_item.get("warnings"),
        "advisory_count": len(wg_item.get("advisory") or []),
        "advisory_titles": [a.get("title") or a.get("rule") or a.get("kind") for a in (wg_item.get("advisory") or [])][:12],
    }
    gt_summary = None
    if isinstance(gt_json, dict):
        gt_summary = {"ok": gt_json.get("ok"), "fail": gt_json.get("fail"), "warn": gt_json.get("warn"),
                      "findings": gt_json.get("findings")}
    entry = {
        "path": str(path),
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "writing_check_rc": wc["returncode"],
        "writing_check_out": (wc["stdout"] + wc["stderr"]).strip(),
        "gate_text_rc": gt["returncode"],
        "gate_text": gt_summary,
        "writing_gate_rc": wg["returncode"],
        "writing_gate": wg_summary,
    }
    out["documents"][tag] = entry
    ok = wc["returncode"] == 0 and gt["returncode"] == 0 and wg["returncode"] == 0
    if not ok:
        all_pass = False
    print(tag, "wc", wc["returncode"], "gt", gt["returncode"], "wg", wg["returncode"],
          wg_summary.get("level"), "ai", (wg_summary.get("ai") or {}).get("ai_score"),
          "blocking", len(wg_summary.get("blocking") or []),
          "gt_fail", (gt_summary or {}).get("fail"), "gt_warn", (gt_summary or {}).get("warn"))

out["all_pass"] = all_pass
txt = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
(HERE / "stage3_v1_jos_doc_gates.json").write_text(txt, encoding="utf-8")
(S3 / "stage3_v1_jos_doc_gates.json").write_text(txt, encoding="utf-8")
print("all_pass", all_pass)
