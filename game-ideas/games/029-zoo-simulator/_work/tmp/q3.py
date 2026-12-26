import json,re,random
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'").lower())
qs=[]
for f in ['08-what-players-liked.md','09-what-players-disliked.md']:
    t=open(f,encoding='utf-8').read()
    for q in re.findall(r'"([^"\n]{18,})"',t):
        qs.append((f[:2],q))
random.seed(29251)
pick=random.sample(qs,6)
for f,q in pick:
    k=norm(q.split('(...)')[0].strip(' .!'))[:40]
    hits=[r for r in rows if k in norm(r['text'])]
    print('##',f,q)
    for r in hits[:2]:
        t=r['text']; i=norm(t).find(k)
        print('   ',r['n'],r['kind'],r['date'],'free' if r['free'] else '','h=%s'%r['hours_then'],'|',t[max(0,i-200):i+len(q)+160].replace('\n',' '))
    if not hits: print('    (not found verbatim; may be translated)')
