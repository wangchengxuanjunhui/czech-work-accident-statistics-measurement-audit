import requests, json, time
s=requests.Session(); out=[]
queries=["quality of official statistics","revision definition administrative data","register based statistics consistency","coverage total survey error","data dissemination official statistics"]
for q in queries:
    for issn in ["0282-423x","0282-423X"]:
        try:
            r=s.get(f"https://api.crossref.org/journals/{issn}/works", params={"query":q,"rows":10,"filter":"from-pub-date:2018-01-01","select":"DOI,title,author,issued,container-title"}, timeout=(5,20))
            r.raise_for_status()
            items=r.json()["message"]["items"]
            rows=[{"doi":it.get("DOI"),"title":(it.get("title") or [""])[0],"year":(it.get("issued",{}).get("date-parts",[[None]])[0][0]),"author":", ".join([a.get("family","") for a in (it.get("author") or [])[:3]]),"journal":(it.get("container-title") or [""])[0]} for it in items]
            out.append({"query":q,"items":rows}); print("OK",q,len(rows),rows[0]["journal"] if rows else "",flush=True); break
        except Exception as e:
            print("ERR",q,issn,str(e)[:80],flush=True)
    time.sleep(0.4)
open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_czech\stage3\retreat_r06\selfcite_jos_raw.json","w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
print("saved",len(out),flush=True)
