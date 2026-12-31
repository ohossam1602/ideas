# new.py KEY REGEX [WIDTH]: hits of a wider list that counts.md does not count yet for KEY
import json,sys,re
k,p=sys.argv[1],re.compile(sys.argv[2],re.I); w=int(sys.argv[3]) if len(sys.argv)>3 else 70
t=open("/home/claude/gmwork/games/069-gang-beasts/_work/counts.md").read()
m=re.search(rf"^## {k}: .*?\((\w)\).*?\n(.*?)\n",t,re.M); h=m[1]; have=set(m[2].split())
c=0
for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl"):
    r=json.loads(l); n=r.get("n") or ""
    if not n.startswith(h) or n in have: continue
    t=re.sub(r"\s+"," ",r["text"]); sp=[]
    for x in p.finditer(t):
        a,b=max(0,x.start()-w),min(len(t),x.end()+w)
        if sp and a<=sp[-1][1]: sp[-1][1]=b
        else: sp.append([a,b])
    if sp: c+=1; print(n+": "+" […] ".join(t[a:b] for a,b in sp[:3]))
print("NEW",c,"HAVE",len(have))
