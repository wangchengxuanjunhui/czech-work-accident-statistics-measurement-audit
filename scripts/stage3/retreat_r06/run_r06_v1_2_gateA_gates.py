# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on R-06 v1.2 Gate A record and companions."""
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


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def parse_chars(wc_out):
    for line in wc_out.splitlines():
        if line.startswith("字数"):
            return int(line.split(":", 1)[1].strip().replace(",", ""))
    return None


def gate_full(path):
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
    wc_out = (wc["stdout"] + wc["stderr"]).strip()
    entry = {
        "path": str(path),
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "writing_check_rc": wc["returncode"],
        "writing_check_out": wc_out,
        "writing_check_chars": parse_chars(wc_out),
        "gate_text_rc": gt["returncode"],
        "gate_text": {
            "ok": gt_json.get("ok"), "fail": gt_json.get("fail"), "warn": gt_json.get("warn"),
            "findings": gt_json.get("findings"),
        } if isinstance(gt_json, dict) else None,
        "writing_gate_rc": wg["returncode"],
        "writing_gate": {
            "level": wg_item.get("level"),
            "ai": wg_item.get("ai"),
            "blocking": wg_item.get("blocking"),
            "warnings": wg_item.get("warnings"),
            "findings": wg_item.get("findings"),
            "advisory_count": len(wg_item.get("findings") or []),
        },
    }
    return entry


record = S3 / "门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md"
self_f = S3 / "论证链自检.md"
ai_f = S3 / "AI使用记录.md"

g_rec = gate_full(record)
gates = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
         "documents": {"gate_a_record_v1_2_jos": g_rec}}
ok = g_rec["writing_check_rc"] == 0 and g_rec["gate_text_rc"] == 0 and g_rec["writing_gate_rc"] == 0
gates["all_pass"] = ok
(HERE / "stage3_v1_2_jos_gateA_doc_gates.json").write_text(
    json.dumps(gates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("gate_a_record_v1_2_jos", "wc", g_rec["writing_check_rc"], "gt", g_rec["gate_text_rc"],
      "wg", g_rec["writing_gate_rc"], g_rec["writing_gate"]["level"],
      "ai", (g_rec["writing_gate"].get("ai") or {}).get("ai_score"),
      "blocking", len(g_rec["writing_gate"].get("blocking") or []),
      "gt_fail", g_rec["gate_text"]["fail"], "gt_warn", g_rec["gate_text"]["warn"],
      "chars", g_rec["writing_check_chars"])

comp = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
all_pass = True
for tag, path in [("self_check", self_f), ("ai_record", ai_f)]:
    e = gate_full(path)
    comp["documents"][tag] = e
    okc = e["writing_check_rc"] == 0 and e["gate_text_rc"] == 0
    all_pass = all_pass and okc
    print(tag, "wc", e["writing_check_rc"], "gt", e["gate_text_rc"], "wg", e["writing_gate_rc"],
          "chars", e["writing_check_chars"], "gt_fail", e["gate_text"]["fail"], "gt_warn", e["gate_text"]["warn"])
comp["all_pass"] = all_pass
(HERE / "stage3_v1_2_jos_gateA_companions_doc_gates.json").write_text(
    json.dumps(comp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("all_pass record", gates["all_pass"], "companions", all_pass)
