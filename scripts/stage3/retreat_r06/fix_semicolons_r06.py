# -*- coding: utf-8 -*-
"""Replace full-width Chinese semicolons in R-06 working records with periods
(outside parentheses) or commas (inside parentheses) so writing_check passes."""
import pathlib

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
files = [S3 / "创新性评估_JOS_v1_20261230.md", S3 / "论证链自检.md", S3 / "AI使用记录.md",
         S3 / "退稿处理记录_R-06_20261230.md"]

for p in files:
    if not p.exists():
        print("missing", p)
        continue
    t = p.read_text(encoding="utf-8")
    n = t.count("；")
    if n == 0:
        print(p.name, "no semicolons")
        continue
    out = []
    depth = 0
    for ch in t:
        if ch == "（":
            depth += 1
            out.append(ch)
        elif ch == "）":
            depth = max(0, depth - 1)
            out.append(ch)
        elif ch == "；":
            out.append("，" if depth > 0 else "。")
        else:
            out.append(ch)
    p.write_text("".join(out), encoding="utf-8")
    print(p.name, "replaced", n)
