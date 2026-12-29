# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 3 v0.1 英文主稿完成"
       "（Manuscript_draft_v0.1.md 237 行 34,245 字节，JPH Original Paper 版式，摘要 233 词，正文 2,897 词，"
       "3 表加 1 图注，23 条 Vancouver 文献含 7 条 JPH 自引，STROBE v1 34 项 33 Reported 与 1 N/A，"
       "补充表 S1 至 S5，数字对账 98 项 0 失败，五份文档三过，AI 率主稿 25.5，"
       "paper_quality_gate 78/100 属缺图件与门 B 的 v0.1 预期，未投稿未上锁）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 3 v0.1 主稿完成")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-160:])
