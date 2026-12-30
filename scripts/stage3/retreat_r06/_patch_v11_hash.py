# -*- coding: utf-8 -*-
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
for name in ["论证链自检.md", "AI使用记录.md"]:
    p = S3 / name
    s = p.read_text(encoding="utf-8")
    s = s.replace("57,656", "57,837").replace("3182b817", "1749dcaa").replace("5,879", "5,907").replace("2,186", "2,214")
    p.write_text(s, encoding="utf-8", newline="\n")

R = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06\verify_en_v1_1_jos.py")
s = R.read_text(encoding="utf-8")
s = s.replace("3182b817a1125dde7313441918abc9e6686c3b0c363a94bf44a716a7d4bc5d4f",
              "1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51")
s = s.replace("main text == 5879", "main text == 5907")
s = s.replace("main_total == 5879", "main_total == 5907")
s = s.replace('"results": 2186', '"results": 2214')
s = s.replace("3182b817", "1749dcaa")
R.write_text(s, encoding="utf-8", newline="\n")
print("updated")
