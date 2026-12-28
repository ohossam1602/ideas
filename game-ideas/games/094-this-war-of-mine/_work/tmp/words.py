import json,re,glob,collections
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
man=' '.join(open(f,encoding='utf-8').read() for f in glob.glob('../[01]*.md')).lower()
c=collections.Counter();ex={}
for r in R:
    t=r['text'].lower()
    if len(re.findall(r'\b(the|and|is|you)\b',t))<8: continue
    for w in set(re.findall(r"[a-z]{4,}",t)):
        s=w[:-1] if w.endswith('s') else w
        s=s[:-2] if s.endswith('ed') else s[:-3] if s.endswith('ing') else s
        if s not in man: c[s]+=1; ex.setdefault(s,r['kind'][0].upper()+re.sub(r'\D','',str(r['n'])))
print(', '.join(f'{w} {n} {ex[w]}' for w,n in c.most_common() if 3<=n<=60))
