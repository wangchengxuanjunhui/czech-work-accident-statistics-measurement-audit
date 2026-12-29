# -*- coding: utf-8 -*-
import sys

sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 2 完成"
       "（13 冻结源，独立复核 60 项 0 失败，DPP 反事实、2023 死亡 78 至 77、ESAW 三因子拆解三项核实条件完成，8 组稳健性含外部对照，创新性复评 37/40，GO 进入阶段 3，未投稿未上锁）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 2 完成")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-160:])
