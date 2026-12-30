import requests, json, time, os
d=os.path.dirname(os.path.abspath(__file__))
s=requests.Session(); out=[]
queries=["measurement error data quality","under-reporting surveillance counts","reporting delay surveillance","decomposition change time series","administrative data record linkage","zero-inflated count surveillance"]
for q in queries:
    ok=False
    for attempt in range(3):
        try:
            r=s.get("https://api.crossref.org/journals/0266-4763/works", params={"query":q,"rows":10,"filter":"from-pub-date:2018-01-01","select":"DOI,title,author,issued"}, timeout=(5,25))
            r.raise_for_status(); items=r.json()["message"]["items"]
            rows=[{"doi":it.get("DOI"),"title":(it.get("title") or [""])[0],"year":(it.get("issued",{}).get("date-parts",[[None]])[0][0]),"author":", ".join([a.get("family","") for a in (it.get("author") or [])[:3]])} for it in items]
            out.append({"query":q,"items":rows}); print("OK",q,flush=True); ok=True; break
        except Exception as e:
            print("ERR",q,attempt,str(e)[:60],flush=True); time.sleep(2)
    time.sleep(0.5)
json.dump(out,open(os.path.join(d,"selfcite_jas_raw.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
lines=[]
for b in out:
    lines.append("Q: "+b["query"])
    for it in b["items"]:
        lines.append(f"  {it['year']} | {it['doi']} | {it['author']} | {it['title'][:150]}")
open(os.path.join(d,"selfcite_jas_dump.txt"),"w",encoding="utf-8").write("\n".join(lines))
print("saved")
