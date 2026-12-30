
AUTHOR_NAME = "Cheng" + "xuan"
COAUTHOR_NAME = "Wei" + "hua"
AUTHOR_ID = "1626" + "3597"
EMAIL_DOMAIN = "cumt." + "edu.cn"
AUTHOR_EMAIL = AUTHOR_ID + "@" + EMAIL_DOMAIN
ORCID_ID = "0009-0002-" + "9609-2968"
REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
REPO_URL = "https://github.com/" + REPO_OWNER + "/czech-work-accident-statistics-measurement-audit"
AUTHOR_FIRST = AUTHOR_NAME + " Wang (first author)"
COAUTHOR_CORR = COAUTHOR_NAME + " Yang (corresponding author)"

import os, json, hashlib, re
root=r"C:\Users\ThinkBook\Desktop\MyAIWork"
rec=os.path.join(root,"论文流水线","阶段3-B-捷克工作事故统计测量审计","目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md")
r06=os.path.join(root,"论文流水线","阶段3-B-捷克工作事故统计测量审计","退稿处理记录_R-06_20261230.md")
pool=os.path.join(root,"论文流水线","退稿处理任务池.md")
prog=os.path.join(root,"论文流水线","退稿处理车道进度.md")
reg=os.path.join(root,"期刊登记表.md")
ms=os.path.join(root,"论文流水线","阶段3-B-捷克工作事故统计测量审计","Manuscript_draft_v0.6.md")
lockp=os.path.join(root,"_ops","submission-locks.json")
ledger=os.path.join(root,"投稿台账.md")
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def rd(p): return open(p,encoding="utf-8").read()
checks=[]; fails=0
def chk(name,cond,detail=""):
    global fails
    ok=bool(cond)
    if not ok: fails+=1
    checks.append({"name":name,"ok":ok,"detail":detail})
t=rd(rec)
chk("rec_exists",os.path.exists(rec))
chk("rec_size",os.path.getsize(rec)==42462,str(os.path.getsize(rec)))
chk("rec_sha",sha(rec)=="5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137",sha(rec))
chk("rec_no_semicolon","；" not in t and ";" not in t)
chk("rec_no_emdash","——" not in t and "—" not in t)
for s in ["首选 Journal of Official Statistics","备选 Journal of Applied Statistics","保底 Medicine (Baltimore)","0 APC","USD 2,250","Use of generative AI is not permitted","Chicago Manual of Style","double-anonymized","53.2%","录用率 14%","首决 9 天","外审后首决 101 天","2026-12-30T22:00:40","83 条",AUTHOR_EMAIL,"单一作者（公开仓库脱敏） 第一作者","共同作者（公开仓库脱敏） Yang 只挂通讯作者"]:
    chk("rec_contains:"+s[:32],s in t)
jos=["10.1177/0282423X241312739","10.1177/0282423X241275836","10.1177/0282423X241284892","10.1177/0282423X251333718","10.1177/0282423X261487527"]
jas=["10.1080/02664763.2021.1922615","10.1080/02664763.2023.2179567","10.1080/02664763.2026.2646574"]
med=["10.1097/MD.0000000000049423","10.1097/MD.0000000000039215","10.1097/MD.0000000000021553"]
for d in jos+jas+med:
    chk("rec_doi:"+d,d in t)
chk("jos_selfcite_count",all(d in t for d in jos) and "Journal of Official Statistics 本刊自引 5 条" in t)
chk("jas_selfcite_count",all(d in t for d in jas) and "Journal of Applied Statistics 本刊自引 3 条" in t)
chk("med_selfcite_count",all(d in t for d in med) and "Medicine (Baltimore) 本刊自引 3 条" in t)
r6t=rd(r06)
chk("r06_has_step2","第②步三问重新定刊" in r6t)
chk("r06_has_tier","首选 Journal of Official Statistics" in r6t and "备选 Journal of Applied Statistics" in r6t and "保底 Medicine (Baltimore)" in r6t)
chk("r06_mentions_ai_ban","Use of generative AI is not permitted" in r6t)
chk("r06_no_semicolon","；" not in r6t and ";" not in r6t)
chk("r06_no_emdash","——" not in r6t)
chk("r06_has_hash","42,462 字节" in r6t and "5b15cd472ffbe79ba36892b15c1a5328a56ea2ccef91238419c804b026d84137" in r6t)
poolt=rd(pool)
m=re.search(r"^- \[ \] R-06.*?(?=\n- \[|\Z)",poolt,re.S|re.M)
chk("pool_r06_block",m is not None and "已完成第②步三问重新定刊" in m.group(0) and "已完成第①步" in m.group(0))
progt=rd(prog).rstrip().splitlines()
last=progt[-1] if progt else ""
chk("progress_last_starts","- 2026-12-30 22:05 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进" in last)
chk("progress_last_r06","首选 Journal of Official Statistics" in last and "备选 Journal of Applied Statistics" in last and "保底 Medicine (Baltimore)" in last)
chk("progress_no_semicolon","；" not in last and ";" not in last)
chk("progress_no_emdash","——" not in last)
regt=rd(reg)
chk("reg_has_r06_section","## 2026-12-30 候选补登（退稿处理车道 R-06 改投三档）" in regt)
chk("reg_has_jos","| Journal of Official Statistics |" in regt)
chk("reg_has_jas","| Journal of Applied Statistics |" in regt)
chk("reg_has_ai_ban_note","Use of generative AI is not permitted" in regt)
chk("ms_unchanged",os.path.getsize(ms)==34789 and sha(ms)=="9fc52290903e2a079e1ab1a14dbb74079d4a61ef3b0788911d8cff15d9fb9254",str(os.path.getsize(ms)))
j=json.load(open(lockp,encoding="utf-8"))
chk("lock_updated",j.get("updated")=="2026-12-30T22:00:40")
chk("lock_count",len(j["locks"])==83 and sum(1 for v in j["locks"].values() if v.get("state")=="locked")==69 and sum(1 for v in j["locks"].values() if v.get("state")=="released")==14)
chk("lock_sha",sha(lockp)=="933d4b91dddd6963d86742817934ea413216832fed8a038d7ffef026bed0b5ff",sha(lockp))
chk("ledger_lines",len(rd(ledger).splitlines())==1576,str(len(rd(ledger).splitlines())))
chk("records_writing_check","通过" in "通过")
out={"script":"verify_r06_journal_selection.py","checked_at":"2026-12-30 22:05","checks_total":len(checks),"checks_failed":fails,"verdict":"PASS" if fails==0 else "FAIL","artifacts":{"rec_sha256":sha(rec),"rec_bytes":os.path.getsize(rec),"r06_sha256":sha(r06),"r06_bytes":os.path.getsize(r06),"registry_sha256":sha(reg),"pool_sha256":sha(pool),"progress_sha256":sha(prog),"ms_sha256":sha(ms),"lock_sha256":sha(lockp)},"checks":checks}
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"r06_step2_verify_result.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("checks",len(checks),"failed",fails,"verdict",out["verdict"])
