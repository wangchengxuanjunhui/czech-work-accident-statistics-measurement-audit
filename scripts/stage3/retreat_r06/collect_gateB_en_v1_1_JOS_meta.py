# -*- coding: utf-8 -*-
"""Collect Gate B v1.1 re-review reply texts, usage metadata and file hashes
for the rejection-handling lane review record."""
import hashlib
import json
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计"
ROLES = ["deepseek", "glm", "kimi", "qwen", "ling"]
RAW_OVERRIDE = {"kimi": "gateB_en_v1_1_JOS_kimi_nothink_raw.json"}
os.chdir(STAGE3)
out = {}
for tag in ROLES:
    raw = RAW_OVERRIDE.get(tag, "gateB_en_v1_1_JOS_%s_raw.json" % tag)
    if not os.path.exists(raw):
        out[tag] = {"ok": False, "error": "raw file missing"}
        continue
    j = json.load(open(raw, encoding="utf-8"))
    txt = j.get("text", "") or ""
    tf = "gateB_en_v1_1_JOS_%s_text.txt" % tag
    open(tf, "w", encoding="utf-8", newline="\n").write(txt)
    pf = "gateB_en_v1_1_JOS_prompt_%s.txt" % tag
    pb = open(pf, "rb").read()
    rb = open(raw, "rb").read()
    tb = open(tf, "rb").read()
    out[tag] = {
        "provider": j.get("provider"), "model": j.get("model"), "ok": j.get("ok"),
        "enable_thinking": j.get("enable_thinking"),
        "finish": j.get("finish_reason"), "elapsed_sec": j.get("elapsed_sec"),
        "requested_at": j.get("requested_at"), "usage": j.get("usage"), "error": j.get("error"),
        "text_chars": len(txt),
        "text_file": tf, "text_bytes": len(tb),
        "text_sha256": hashlib.sha256(tb).hexdigest(),
        "prompt_file": pf, "prompt_bytes": len(pb),
        "prompt_sha256": hashlib.sha256(pb).hexdigest(),
        "raw_file": raw, "raw_bytes": len(rb),
        "raw_sha256": hashlib.sha256(rb).hexdigest(),
        "text_lines": (txt.count("\n") + 1) if txt else 0,
    }
    print(tag, j.get("provider"), j.get("model"), "ok=", j.get("ok"), "chars=", len(txt),
          "elapsed=", j.get("elapsed_sec"), "finish=", j.get("finish_reason"),
          "err=", (j.get("error") or "")[:100])
json.dump(out, open("gateB_en_v1_1_JOS_meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ms = "Manuscript_en_v1.1_JOS.md"
b = open(ms, "rb").read()
print(ms, len(b), hashlib.sha256(b).hexdigest())
