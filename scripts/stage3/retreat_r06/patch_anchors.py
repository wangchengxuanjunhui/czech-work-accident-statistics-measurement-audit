# -*- coding: utf-8 -*-
import pathlib

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
p = S3 / "论证链自检.md"
t = p.read_text(encoding="utf-8")
repls = [
    ("L15 与 L143 明说审计不能排除真实发生率同时变化", "L145 明说审计不能排除真实发生率同时变化"),
    ("L159 与 L103 明说这是会计情景", "L161 与 L103 明说这是会计情景"),
    ("L123 与 L133 用 LFS 外部核对；死亡差距因无死亡受雇分母未分解，L121 明说", "L133 用 LFS 外部核对；死亡差距因无死亡受雇分母未分解，L123 明说"),
    ("Manuscript_en_v1_JOS.md L15（不排除发生率同时变化）", "Manuscript_en_v1_JOS.md L145（不排除发生率同时变化）"),
    ("L123（SÚIP 与国内缺勤超 3 天计数的 16.10% 与 15.20% 残差未解释；ESAW NACE 未分配 4,048 与 5,128，+26.68%）、L121（死亡差距未分解）", "L121（SÚIP 与国内缺勤超 3 天计数的 16.10% 与 15.20% 残差未解释；ESAW NACE 未分配 4,048 与 5,128，+26.68%）、L123（死亡差距未分解）"),
    ("L159（局限集中一段：", "L161（局限集中一段："),
    ("局限集中在 Subsection 5.4 一段（L159）", "局限集中在 Subsection 5.4 一段（L161）"),
]
for a, b in repls:
    if a in t:
        t = t.replace(a, b)
    else:
        print("not found:", a[:50])
p.write_text(t, encoding="utf-8")

p2 = S3 / "AI使用记录.md"
t2 = p2.read_text(encoding="utf-8")
t2 = t2.replace(
    "5 条 JOS 自引已实质进入 v1 正文（L17、L57、L71、L147、L155）",
    "5 条 JOS 自引已实质进入 v1 正文（Introduction L17，Discussion L149、L155-L157 与文献表 L183-L229）",
)
p2.write_text(t2, encoding="utf-8")
print("done")
