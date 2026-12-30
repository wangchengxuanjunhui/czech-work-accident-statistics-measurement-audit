import requests, json, time
out=[]
jobs=[
 ("Medicine", "0025-7974", ["occupational injury statistics surveillance","work accident data quality","occupational mortality surveillance","reporting quality STROBE observational studies","data consistency public health surveillance","workers compensation occupational injuries"]),
 ("JOS", "0282-4233", ["quality of official statistics","revision of official statistics","definition changes official statistics","administrative data quality","register based statistics consistency","coverage measurement official statistics"]),
 ("WHS", "2165-0799", ["occupational injury surveillance","workplace injury statistics","workers compensation data quality","occupational health data reporting","injury reporting occupational health"]),
]
for jname,issn,queries in jobs:
    for q in queries:
        try:
            r=requests.get(f"https://api.crossref.org/journals/{issn}/works", params={"query":q,"rows":8,"filter":"from-pub-date:2019-01-01","select":"DOI,title,author,published,container-title,issued"}, timeout=40)
            r.raise_for_status()
            items=r.json()["message"]["items"]
            out.append({"journal":jname,"query":q,"items":[{"doi":it.get("DOI"),"title":(it.get("title") or [""])[0],"year":(it.get("issued",{}).get("date-parts",[[None]])[0][0]),"author":", ".join([a.get("family","") for a in (it.get("author") or [])[:3]])} for it in items]})
            time.sleep(0.4)
        except Exception as e:
            out.append({"journal":jname,"query":q,"error":str(e)})
open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06\selfcite_candidates_r06_raw.json","w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
print("done", sum(1 for x in out if "items" in x), "of", len(out))
