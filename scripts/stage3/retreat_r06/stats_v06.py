import re, os, hashlib
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计\Manuscript_draft_v0.6.md"
t=open(p,encoding="utf-8").read()
print("bytes",os.path.getsize(p),"chars",len(t),"lines",len(t.splitlines()))
sha=hashlib.sha256(open(p,"rb").read()).hexdigest(); print("sha",sha)
print("sha_lf",hashlib.sha256(t.replace("\r\n","\n").encode()).hexdigest())
# abstract
m=re.search(r"## Abstract\n(.*?)\n## Introduction",t,re.S); abst=m.group(1) if m else ""
print("abstract words",len(re.findall(r"[A-Za-z0-9%.\-]+",abst)))
# sections
secs=re.split(r"\n## ",t)
for s in secs:
    title=s.split("\n",1)[0][:50]
    body=s.split("\n",1)[1] if "\n" in s else ""
    wc=len(re.findall(r"[A-Za-z0-9][A-Za-z0-9%.,'()\-]*",body))
    print(title,"->",wc)
# refs
refs=re.search(r"## References\n(.*?)\n## Tables",t,re.S).group(1)
print("refs",len([l for l in refs.splitlines() if re.match(r"^\d+\.",l)]))
print("figures",len(re.findall(r"!\[Figure",t)))
print("tables",len(re.findall(r"^### Table ",t,re.M)))
