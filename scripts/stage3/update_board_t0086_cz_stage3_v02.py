# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 3 v0.2 图件与嵌图完成"
       "（两幅 600 dpi 图件 Figure1 4016×6360 与 Figure2 4016×5520 与图源 CSV 52 行与 70 行与 figure_sources.json 与"
       "独立核验 137 项 0 失败，主稿 v0.2 213 行 34,297 字节 摘要 233 词 正文 2,898 词 2 表加 2 图共 4 项，"
       "Table 3 移补充表 S6，STROBE v2 33 Reported 加 1 N/A，补充表 S1 至 S6，数字对账 109 项 0 失败，"
       "五份文档三过 AI 率主稿 26.5，paper_quality_gate 92/100 仅缺门 B 属预期，未投稿未上锁）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 3 v0.2 图件与嵌图完成")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-200:])
