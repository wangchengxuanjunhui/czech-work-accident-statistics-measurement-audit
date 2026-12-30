# -*- coding: utf-8 -*-
from pathlib import Path

root = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
s3 = root / "阶段3-B-捷克工作事故统计测量审计"
for f in ["门A_逐页目检记录_en_v1.1_JOS_2026-12-30.md", "论证链自检.md"]:
    p = s3 / f
    t = p.read_text(encoding="utf-8")
    t = t.replace("816,986 字节、SHA-256 `2cf2dd5a…`", "816,984 字节、SHA-256 `80e29669…`")
    t = t.replace("635,154 字节、SHA-256 `cafe1f7e…`", "633,335 字节、SHA-256 `3d2b6b57…`")
    t = t.replace("816,986 字节、SHA-256 2cf2dd5a…", "816,984 字节、SHA-256 80e29669…")
    t = t.replace("635,154 字节、SHA-256 cafe1f7e…", "633,335 字节、SHA-256 3d2b6b57…")
    p.write_text(t, encoding="utf-8", newline="\n")
    print(f, "ok", "816,986" not in t, "2cf2dd5a" not in t, "cafe1f7e" not in t)

rec = s3 / "退稿处理记录_R-06_20261230.md"
t = rec.read_text(encoding="utf-8")
marker = "## 十三、第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检"
if marker in t:
    idx = t.index("\n\n" + marker)
    t = t[:idx] + "\n"
    rec.write_text(t, encoding="utf-8", newline="\n")
    print("record section removed")

pool = root / "退稿处理任务池.md"
t = pool.read_text(encoding="utf-8")
lines = [l for l in t.splitlines(keepends=True) if "已完成第③步 U4 门禁全链第八项 门 A v1.1" not in l]
pool.write_text("".join(lines), encoding="utf-8", newline="\n")
print("pool entry removed")

prog = root / "退稿处理车道进度.md"
t = prog.read_text(encoding="utf-8")
lines = [l for l in t.splitlines(keepends=True)
         if not (l.startswith("- ") and "退稿处理车道 R-06 推进" in l and "第③步 U4 门禁全链第八项 门 A v1.1 逐页校样与逐页目检完成" in l)]
prog.write_text("".join(lines), encoding="utf-8", newline="\n")
print("progress entry removed")
