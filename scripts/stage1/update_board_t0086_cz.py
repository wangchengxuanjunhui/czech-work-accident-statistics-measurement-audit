# -*- coding: utf-8 -*-
import sys

sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 1 完成"
       "（数据核对 74 项 0 失败，两版报告 120 格 2 格修订，创新性自评 34/40，CONDITIONAL GO 进入阶段 2，未投稿未上锁）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 1 完成")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-120:])
