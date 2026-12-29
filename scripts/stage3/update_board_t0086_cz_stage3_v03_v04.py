# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts")
import board

text = board.read_text()
tasks = board.parse_tasks(text)
t = board.find(tasks, "T-0086")
add = ("；round-027 候选 3 捷克 ČSÚ 工作事故与 DPN 2015–2025 测量审计 阶段 3 门 B v1 五家与 v2 四家（含新厂商 Seed）复评 P0 清零并出 v0.4"
       "（v1 五家四家 P0 none，Ling 唯一 P0 为幻觉裁决不成立，P1 合并 12 项 10 改毕 1 部分 1 不成立，P2 16 项；v2 四家全部 P0 none 且 P0_REMAINS no，P1 11 项 10 改毕 1 不采纳，P2 16 项；"
       "v0.3 34,218 字节 210 行 a6585f1c，v0.4 35,078 字节 210 行 be1d2c8a，摘要 247 词 正文 2,885 词 含标题 2,988 词，20 条文献 3 条 JPH 自引，STROBE v4 33 Reported 加 1 N/A，"
       "补充表 v04，两幅 600 dpi 图与图注重建核验 137 项 0 失败，对账 v03 122 项与 v04 131 项 0 失败，七份文档三过 gate_text FAIL 0 与 WARN 0 主稿 AI 率 25.2，"
       "paper_quality_gate 100/100 PASS；未投稿未上锁未推飞书）")
if add not in t["阻塞原因"]:
    t["阻塞原因"] = (t["阻塞原因"] or "") + add
    t["更新"] = board.now()
    board.write_tasks(text, tasks)
    board.audit("T-0086 ｜ 备注追加 round-027 候选 3 捷克阶段 3 门 B v1/v2 与 v0.4 完成")
    print("updated")
else:
    print("already present")
print(t["阻塞原因"][-160:])
