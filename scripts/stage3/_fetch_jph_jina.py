import urllib.request, re, json
# Use r.jina.ai reader proxy as a fallback text fetcher
for target in ["https://academic.oup.com/jpubhealth/pages/author-guidelines"]:
    url="https://r.jina.ai/"+target
    try:
        req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        txt=urllib.request.urlopen(req, timeout=40).read().decode("utf-8","replace")
        print("LEN", len(txt))
        i=txt.find("Preparing your manuscript")
        print("idx", i)
        seg=txt[i:i+16000] if i>0 else txt[:3000]
        print(seg)
    except Exception as e:
        print("ERR", type(e).__name__, e)
