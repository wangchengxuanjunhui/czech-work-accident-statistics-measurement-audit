# -*- coding: utf-8 -*-
"""Launch Gate B v1.2 re-review calls for the rejection-handling lane R-06
(Czech work accident statistics measurement audit, Journal of Official Statistics
Manuscript_en_v1.2_JOS.md) in parallel across five different vendors:
- deepseek (DeepSeek deepseek-v4-pro; main adversarial + verification; v1 and v1.1 participant)
- glm      (Zhipu GLM-5.3 via SiliconFlow; verification + adversarial; v1 and v1.1 participant)
- kimi     (Moonshot Kimi-K2.6 via SiliconFlow, enable_thinking=false; v1 first-round non-participant, v1.1 participant)
- qwen     (Alibaba Qwen3.6-35B-A3B via SiliconFlow; independent adversarial; v1 and v1.1 participant)
- ling     (inclusionAI Ling-flash-2.0 via SiliconFlow; quick independent verification; v1 and v1.1 participant)
"""
import subprocess
import sys
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\run_gateB_vendor_cz.py")
RUN_NOTHINK = SRC / "run_gateB_vendor_nothink.py"
SPECS = [
    ("deepseek", RUN, "deepseek", "deepseek-v4-pro", "gateB_en_v1_2_JOS_prompt_deepseek.txt",
     "gateB_en_v1_2_JOS_deepseek_raw.json", 32000, 2400),
    ("glm", RUN, "siliconflow", "zai-org/GLM-5.3", "gateB_en_v1_2_JOS_prompt_glm.txt",
     "gateB_en_v1_2_JOS_glm_raw.json", 32000, 2400),
    ("kimi", RUN_NOTHINK, "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_en_v1_2_JOS_prompt_kimi.txt",
     "gateB_en_v1_2_JOS_kimi_raw.json", 16000, 2400),
    ("qwen", RUN, "siliconflow", "Qwen/Qwen3.6-35B-A3B", "gateB_en_v1_2_JOS_prompt_qwen.txt",
     "gateB_en_v1_2_JOS_qwen_raw.json", 16000, 1200),
    ("ling", RUN, "siliconflow", "inclusionAI/Ling-flash-2.0", "gateB_en_v1_2_JOS_prompt_ling.txt",
     "gateB_en_v1_2_JOS_ling_raw.json", 16000, 1200),
]
procs = []
for key, run_script, prov, model, pf, out, mt, to in SPECS:
    log = open(SRC / ("gateB_en_v1_2_JOS_%s_run.log" % key), "w", encoding="utf-8")
    p = subprocess.Popen(
        [sys.executable, str(run_script), prov, model,
         str(STAGE3 / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
        stdout=log, stderr=subprocess.STDOUT, cwd=str(STAGE3))
    procs.append((key, p, log))
    print("started", key, prov, model, flush=True)
for key, p, log in procs:
    rc = p.wait()
    log.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)
