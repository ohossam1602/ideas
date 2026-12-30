import json,re
d={}
for l in open('_work/reviews/raw.jsonl'):
    r=json.loads(l); d[r['n']]=r
def c(n,pat,w=350):
    t=' '.join(d[n]['text'].split())
    ms=list(re.finditer(pat,t,re.I))
    print(f"[{n}] {d[n]['date']} {d[n]['language']} {len(ms)} hits")
    for m in ms[:4]: print('   ...',t[max(0,m.start()-w):m.end()+w])
c('P223','двер|мост'); c('N261','repetitive|loop',250); c('N125','.',300) if 0 else None
for n in 'P191 P502 P557 P563 P763 P770'.split(): c(n,'lore|story',150)
for n in 'N176 N297 N645 N372 N237 N671'.split(): print(n,d[n]['date'],' '.join(d[n]['text'].split())[:900],'\n')
t=' '.join(d['N261']['text'].split()); i=t.find('4. '); print(t[i:i+1800])
print(d['P144']['text'][-1500:])
