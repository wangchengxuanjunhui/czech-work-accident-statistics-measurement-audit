import json, os, hashlib, datetime
root=r"C:\Users\ThinkBook\Desktop\MyAIWork"
lockp=os.path.join(root,"_ops","submission-locks.json")
j=json.load(open(lockp,encoding="utf-8"))
lines=open(os.path.join(root,"投稿台账.md"),encoding="utf-8").read().splitlines()
cands=["Journal of Official Statistics","Journal of Applied Statistics","Medicine (Baltimore)","Workplace Health & Safety"]
res={"checked_at":"2026-12-30 22:xx","lock_updated":j.get("updated"),"lock_total":len(j["locks"]),"locked":sum(1 for v in j["locks"].values() if v.get("state")=="locked"),"released":sum(1 for v in j["locks"].values() if v.get("state")=="released"),"lock_sha256":hashlib.sha256(open(lockp,"rb").read()).hexdigest(),"ledger_lines":len(lines),"candidates":{}}
for c in cands:
    lh=[]
    for k,v in j["locks"].items():
        for t in (v.get("targets") or {}):
            if t.strip().lower()==c.lower():
                lh.append({"key":k,"state":v.get("state"),"title":v.get("title"),"locked_at":v.get("locked_at"),"released_at":v.get("released_at")})
    li=[i+1 for i,l in enumerate(lines) if c.lower() in l.lower()]
    res["candidates"][c]={"lock_hits":len(lh),"locks":lh,"ledger_literal_hits":li[:20],"ledger_hit_count":len(li)}
open(os.path.join(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06","r06_lock_ledger_check_20261230.json"),"w",encoding="utf-8").write(json.dumps(res,ensure_ascii=False,indent=1))
print("written")
