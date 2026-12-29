# -*- coding: utf-8 -*-
import re
import urllib.request

u = "https://suip.gov.cz/pracovni-urazovost-v-cr"
req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
with open("_cache/suip_page.html", "w", encoding="utf-8") as f:
    f.write(html)
for m in re.finditer(r"href=['\"]([^'\"]+)['\"]", html):
    h = m.group(1)
    if "pdf" in h.lower() or "documents" in h:
        print(h[:320])
