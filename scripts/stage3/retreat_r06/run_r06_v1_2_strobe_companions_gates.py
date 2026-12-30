# -*- coding: utf-8 -*-
"""Run writing_check and gate_text on the two updated new-rule files (R-06 v1.2 STROBE round)."""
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

docs = [
    ("self_check", S3 / "论证链自检.md"),
    ("ai_record", S3 / "AI使用记录.md"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def parse_chars(wc_out):
    for line in wc_out.splitlines():
        if line.startswith("字数"):
            return int(line.split(":", 1)[1].strip().replace(",", ""))
    return None


out = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
all_pass = True
for tag, path in docs:
    wc = run([PY, WRITING_CHECK, str(path)])
    gt = run([PY, GATE_TEXT, str(path), "--json"])
    try:
        gt_json = json.loads(gt["stdout"])
    except Exception:
        gt_json = None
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
        "writing_check_chars": parse_chars((wc["stdout"] + wc["stderr"]).strip()),
        "gate_text_rc": gt["returncode"],
        "gate_text": gt_summary,
    }
    out["documents"][tag] = entry
    ok = wc["returncode"] == 0 and gt["returncode"] == 0
    if not ok:
        all_pass = False
    print(tag, "wc", wc["returncode"], "gt", gt["returncode"],
          "chars", entry["writing_check_chars"],
          "gt_fail", (gt_summary or {}).get("fail"), "gt_warn", (gt_summary or {}).get("warn"))
    print("  wc:", entry["writing_check_out"].splitlines()[:6])

out["all_pass"] = all_pass
(HERE / "stage3_v1_2_jos_strobe_companions_doc_gates.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("all_pass", all_pass)
