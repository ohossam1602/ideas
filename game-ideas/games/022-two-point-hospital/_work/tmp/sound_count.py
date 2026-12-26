import json,re
P=re.compile(r"radio|announcer|tannoy|music|soundtrack|voice|\bDJ\b|radyo|m[uü]zik|radio|musik|musique|m[uú]sica|\u0440\u0430\u0434\u0438\u043e|\u043c\u0443\u0437\u044b\u043a|\u043e\u0437\u0432\u0443\u0447|\u5e7f\u64ad|\u97f3\u4e50|\u914d\u97f3|\u7535\u53f0|\ub77c\ub514\uc624|\uc74c\uc545|\u30e9\u30b8\u30aa|\u97f3\u697d",re.I)
c={}
t={}
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l)
    k=r["kind"]; t[k]=t.get(k,0)+1
    if P.search(r.get("text","")): c[k]=c.get(k,0)+1
print(c,t)
