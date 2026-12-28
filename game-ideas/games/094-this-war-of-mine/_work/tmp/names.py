import json,re,glob,collections
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
man=' '.join(open(f,encoding='utf-8').read() for f in glob.glob('../[01]*.md')).lower()
c=collections.Counter();ex={}
for r in R:
    t=re.sub(r'\s+',' ',r['text'])
    seen=set(re.findall(r"(?<=[a-z,;] )[A-Z][a-z]{2,}(?: [A-Z][a-z]+)*",t))
    for w in seen:
        if w.lower() not in man: c[w]+=1; ex.setdefault(w,(r['kind'][0].upper()+re.sub(r'\D','',str(r['n']))))
print(', '.join(f'{w} {n} {ex[w]}' for w,n in c.most_common(330)))
