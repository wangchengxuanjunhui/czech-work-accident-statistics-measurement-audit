import requests, json, time, sys
s=requests.Session()
out=[]
jobs=[
 ("Medicine", "0025-7974", ["occupational injury statistics surveillance","data quality surveillance reporting"]),
 ("JOS", "0282-4233", ["quality of official statistics","revision definition administrative data"]),
 ("JAS", "0266-4763", ["official statistics data quality","surveillance count data reporting"]),
]
for jname,issn,queries in jobs:
    for q in queries:
        try:
            r=s.get(f"https://api.crossref.org/journals/{issn}/works", params={"query":q,"rows":10,"filter":"from-pub-date:2019-01-01","select":"DOI,title,author,issued"}, timeout=(5,20))
            r.raise_for_status()
            items=r.json()["message"]["items"]
            rows=[{"doi":it.get("DOI"),"title":(it.get("title") or [""])[0],"year":(it.get("issued",{}).get("date-parts",[[None]])[0][0]),"author":", ".join([a.get("family","") for a in (it.get("author") or [])[:3]])} for it in items]
            out.append({"journal":jname,"query":q,"items":rows})
            print("OK",jname,len(rows),flush=True)
        except Exception as e:
            out.append({"journal":jname,"query":q,"error":str(e)})
            print("ERR",jname,str(e)[:80],flush=True)
        time.sleep(0.5)
open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06\selfcite_candidates_r06_raw.json","w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
print("saved",len(out),flush=True)
