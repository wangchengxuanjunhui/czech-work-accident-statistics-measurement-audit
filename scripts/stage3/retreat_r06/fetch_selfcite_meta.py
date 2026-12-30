import requests, json, time, os
d=os.path.dirname(os.path.abspath(__file__))
out={}
# PubMed
pmids="42363500,39121330,32756212,32297842,31540565,38415697,39744972"
try:
    r=requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", params={"db":"pubmed","id":pmids,"retmode":"json"}, timeout=30)
    r.raise_for_status(); res=r.json()["result"]
    for pid in pmids.split(","):
        it=res.get(pid,{})
        out[pid]={"title":it.get("title"),"source":it.get("source"),"pubdate":it.get("pubdate"),"volume":it.get("volume"),"issue":it.get("issue"),"pages":it.get("pages"),"authors":[a.get("name") for a in it.get("authors",[])],"doi":next((x.get("value") for x in it.get("articleids",[]) if x.get("idtype")=="doi"),"")}
    print("pubmed ok",len(out),flush=True)
except Exception as e:
    print("pubmed err",e,flush=True)
# Crossref for JOS DOIs
dois=["10.1177/0282423x241312739","10.1177/0282423x241275836","10.1177/0282423x261487527","10.1177/0282423x241284892","10.1177/0282423x251333718"]
s=requests.Session()
for doi in dois:
    for attempt in range(3):
        try:
            r=s.get(f"https://api.crossref.org/works/{doi}", timeout=(5,25)); r.raise_for_status(); m=r.json()["message"]
            out[doi]={"title":(m.get("title") or [""])[0],"container":(m.get("container-title") or [""])[0],"volume":m.get("volume"),"issue":m.get("issue"),"page":m.get("page"),"issued":m.get("issued",{}).get("date-parts"),"published":m.get("published",{}).get("date-parts"),"authors":[(a.get("given","")+" "+a.get("family","")).strip() for a in m.get("author",[])],"doi":doi}
            print("CR ok",doi,flush=True); break
        except Exception as e:
            print("CR err",doi,attempt,str(e)[:70],flush=True); time.sleep(2)
open(os.path.join(d,"selfcite_metadata_r06.json"),"w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
print("saved",len(out))
