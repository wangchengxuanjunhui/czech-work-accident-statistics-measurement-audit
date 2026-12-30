# -*- coding: utf-8 -*-
from pathlib import Path

f = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计\退稿处理记录_R-06_20261230.md")
s = f.read_text(encoding="utf-8")
i = s.find("新规两项文件同步")
j = s.find("\n", i)
line = s[i:j]
add = " 并重跑 verify_en_v1_jos.py 422 项断言 0 失败（verify_en_v1_jos_result.json 的 companions 哈希随两项文件更新）。"
if "并重跑 verify_en_v1_jos.py" not in line:
    s = s[:i] + line.rstrip() + add + s[j:]
    f.write_text(s, encoding="utf-8")
    print("patched")
else:
    print("already")
