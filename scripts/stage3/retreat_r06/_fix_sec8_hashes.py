# -*- coding: utf-8 -*-
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
for name in ["退稿处理记录_R-06_20261230.md"]:
    f = S3 / name
    s = f.read_text(encoding="utf-8")
    i = s.find("## 八、")
    assert i > 0
    head, tail = s[:i], s[i:]
    pairs = [("14,705 字节", "15,374 字节"), ("6abd46bf", "fa6086bb"),
             ("5,942 字节", "6,304 字节"), ("109b9ad8", "09ebd992")]
    n = 0
    for a, b in pairs:
        if a in tail:
            n += tail.count(a)
            tail = tail.replace(a, b)
    f.write_text(head + tail, encoding="utf-8")
    print(name, "replaced", n)
