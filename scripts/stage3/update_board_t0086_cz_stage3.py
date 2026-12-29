# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 3 启动"
       "（新建阶段 3 目录，门户复测 Springer Nature 六入口仍 503，锁 75 条 locked 65 released 10 捷克 0 命中，"
       "定刊首选 Journal of Public Health 与备选 SJWEH 与保底 Epidemiology and Health，"
       "8 条 JPH 本刊自引 8/8 VERIFIED 与 clear，创新性复评 37/40，三份文档门禁全过，"
       "paper_quality_gate 64/100 属开场预期，未投稿未上锁）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 3 启动")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-200:])
