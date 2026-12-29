import re, urllib.request, sys
url="https://academic.oup.com/jpubhealth/pages/author-guidelines"
req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/158 Safari/537.36"})
try:
    html=urllib.request.urlopen(req, timeout=25).read().decode("utf-8","replace")
    print("LEN", len(html))
    i=html.find("Preparing your manuscript")
    print("idx", i)
    # strip tags roughly
    seg=html[i:i+120000] if i>0 else html[:5000]
    seg=re.sub(r"<script.*?</script>|<style.*?</style>","",seg,flags=re.S)
    seg=re.sub(r"<[^>]+>"," ",seg)
    seg=re.sub(r"\s+"," ",seg)
    print(seg[:12000])
except Exception as e:
    print("ERR", type(e).__name__, e)
