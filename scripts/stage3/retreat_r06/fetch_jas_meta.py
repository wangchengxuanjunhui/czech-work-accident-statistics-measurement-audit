import requests, json, time, os
d=os.path.dirname(os.path.abspath(__file__))
dois=["10.1080/02664763.2021.1922615","10.1080/02664763.2026.2646574","10.1080/02664763.2023.2179567","10.1080/02664763.2025.2458134"]
out={}
for doi in dois:
    for a in range(3):
        try:
            r=requests.get(f"https://api.crossref.org/works/{doi}",timeout=(5,25)); r.raise_for_status(); m=r.json()["message"]
            out[doi]={"title":(m.get("title") or [""])[0],"container":(m.get("container-title") or [""])[0],"volume":m.get("volume"),"issue":m.get("issue"),"page":m.get("page"),"issued":m.get("issued",{}).get("date-parts"),"authors":[(a.get("given","")+" "+a.get("family","")).strip() for a in m.get("author",[])]}
            print("OK",doi,flush=True); break
        except Exception as e:
            print("ERR",doi,a,str(e)[:60],flush=True); time.sleep(2)
json.dump(out,open(os.path.join(d,"selfcite_jas_meta.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("saved",len(out))
