import os
root=r"C:\Users\ThinkBook\Desktop\MyAIWork"
# record
rp=os.path.join(root,"论文流水线","阶段3-B-捷克工作事故统计测量审计","退稿处理记录_R-06_20261230.md")
t=open(rp,encoding="utf-8").read()
t=t.replace("39,857 字节，SHA-256 841dd4ba5966953f82f63bfc63fdc6738ce1a71001b9bee45af84717099ae79f","42,462 字节，SHA-256 5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137")
if "中文期刊第一作者身份核实" not in t:
    t=t.replace("- 产出文件：","- 其他合规项：本稿改投方向为 SCI(E) 英文期刊，不投中文核心，按 2026-12-28 用户令中文核心暂停至基金号，中文刊一作身份核实不适用。\n- 产出文件：")
open(rp,"w",encoding="utf-8").write(t)
# pool
pp=os.path.join(root,"论文流水线","退稿处理任务池.md")
t=open(pp,encoding="utf-8").read()
t=t.replace("39,857 字节，SHA-256 841dd4ba…","42,462 字节，SHA-256 5b15cd47…")
open(pp,"w",encoding="utf-8").write(t)
# progress
gp=os.path.join(root,"论文流水线","退稿处理车道进度.md")
t=open(gp,encoding="utf-8").read()
t=t.replace("39,857 字节，SHA-256 841dd4ba5966953f82f63bfc63fdc6738ce1a71001b9bee45af84717099ae79f","42,462 字节，SHA-256 5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137")
open(gp,"w",encoding="utf-8").write(t)
# verify script
vp=os.path.join(os.path.dirname(os.path.abspath(__file__)),"verify_r06_journal_selection.py")
t=open(vp,encoding="utf-8").read()
t=t.replace("os.path.getsize(rec)==39857","os.path.getsize(rec)==42462").replace("841dd4ba5966953f82f63bfc63fdc6738ce1a71001b9bee45af84717099ae79f","5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137")
open(vp,"w",encoding="utf-8").write(t)
print("updated")
