import requests, json, time, os
d=os.path.dirname(os.path.abspath(__file__))
def pubmed(term, retmax=40):
    r=requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db":"pubmed","term":term,"retmax":retmax,"retmode":"json","sort":"relevance"}, timeout=30)
    r.raise_for_status()
    ids=r.json()["esearchresult"]["idlist"]
    if not ids: return [],0
    time.sleep(0.4)
    s=requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", params={"db":"pubmed","id":",".join(ids),"retmode":"json"}, timeout=30)
    s.raise_for_status()
    rec=s.json()["result"]
    out=[]
    for pid in ids:
        it=rec.get(pid,{})
        out.append({"pmid":pid,"title":it.get("title",""),"source":it.get("source",""),"pubdate":it.get("pubdate",""),"doi":next((x.get("value") for x in it.get("articleids",[]) if x.get("idtype")=="doi"),""),"authors":", ".join([a.get("name","") for a in (it.get("authors") or [])[:3]])})
    return out, int(r.json()["esearchresult"].get("count","0"))
jobs=[
 ("Medicine", ["\"Medicine (Baltimore)\"[Journal] AND (occupational injur*[Title/Abstract] OR work-related injur*[Title/Abstract] OR work accident*[Title/Abstract] OR occupational accident*[Title/Abstract]) AND 2019:2026[dp]",
               "\"Medicine (Baltimore)\"[Journal] AND (occupational health[Title/Abstract] OR occupational safety[Title/Abstract] OR workers compensation[Title/Abstract] OR surveillance[Title/Abstract]) AND 2019:2026[dp]",
               "\"Medicine (Baltimore)\"[Journal] AND (data quality[Title/Abstract] OR reporting quality[Title/Abstract] OR completeness[Title/Abstract] OR consistency[Title/Abstract]) AND 2019:2026[dp]"]),
 ("WHS", ["\"Workplace Health Saf\"[Journal] AND (injur*[Title/Abstract] OR accident*[Title/Abstract] OR workers compensation[Title/Abstract] OR surveillance[Title/Abstract] OR data[Title/Abstract]) AND 2019:2026[dp]",
          "\"Workplace Health Saf\"[Journal] AND (occupational safety[Title/Abstract] OR occupational injury[Title/Abstract] OR workplace injury[Title/Abstract] OR reporting[Title/Abstract]) AND 2019:2026[dp]"])
]
res={}
for jname,terms in jobs:
    res[jname]=[]
    for term in terms:
        try:
            items,cnt=pubmed(term)
            res[jname].append({"term":term,"count":cnt,"items":items})
            print("OK",jname,cnt,len(items),flush=True)
        except Exception as e:
            res[jname].append({"term":term,"error":str(e)}); print("ERR",jname,str(e)[:80],flush=True)
        time.sleep(0.4)
open(os.path.join(d,"selfcite_pubmed_r06.json"),"w",encoding="utf-8").write(json.dumps(res,ensure_ascii=False,indent=1))
out=[]
for j,blocks in res.items():
    out.append("### "+j)
    for b in blocks:
        out.append("TERM: "+b["term"]+" count="+str(b.get("count")))
        for it in b.get("items",[]):
            out.append(f"  {it['pmid']} | {it['pubdate']} | {it['doi']} | {it['authors']} | {it['title'][:140]}")
open(os.path.join(d,"selfcite_pubmed_r06.txt"),"w",encoding="utf-8").write("\n".join(out))
print("saved")
