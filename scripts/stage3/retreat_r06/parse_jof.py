import re, html, os
d=os.path.dirname(os.path.abspath(__file__))
t=open(os.path.join(d,"jof_guidelines.html"),encoding="utf-8").read()
t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
t=re.sub(r"<[^>]+>","\n",t); t=html.unescape(t)
lines=[l.strip() for l in t.splitlines() if l.strip()]
txt="\n".join(lines)
open(os.path.join(d,"jof_guidelines.txt"),"w",encoding="utf-8").write(txt)
print("chars",len(txt))
