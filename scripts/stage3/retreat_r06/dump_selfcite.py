import json, os
d=os.path.dirname(os.path.abspath(__file__))
out=[]
def dump(fn,label):
    data=json.load(open(os.path.join(d,fn),encoding="utf-8"))
    out.append("### "+label)
    seen=set()
    for block in data:
        out.append("Q: "+str(block.get("query")))
        for it in block.get("items",[]):
            if it["doi"] in seen: continue
            seen.add(it["doi"])
            out.append(f"  {it['year']} | {it['doi']} | {it['author']} | {it['title'][:150]}")
dump("selfcite_candidates_r06_raw.json","Medicine + JAS")
dump("selfcite_jos_raw.json","JOS")
open(os.path.join(d,"selfcite_dump.txt"),"w",encoding="utf-8").write("\n".join(out))
print("written",len(out))
