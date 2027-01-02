import json,re,glob,sys
R={}
for l in open('../reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); R[d['n']]=d
cit={}
for f in sorted(glob.glob('../../[01]*.md')):
    fn=f.split('/')[-1][:2]
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            cit.setdefault(m.group(1),[]).append((fn,i,l,m.start()))
print(len(cit))
json.dump({k:[(a,b,l[max(0,s-170):s+30]) for a,b,l,s in v] for k,v in cit.items()},open('r2_cited.json','w'))
ks=sorted(cit,key=lambda k:(k[0],int(k[1:])))
out=open('r2_cited.txt','w')
for k in ks:
    r=R.get(k)
    if not r: print('MISSING',k); continue
    out.write(f"#### {k} {r['date']} {r['language']} h{r['hours_then']} votes{r['helpful']} len{len(r['text'])}\n")
    for a,b,l,s in cit[k]:
        out.write(f"  [{a}:{b}] ...{l[max(0,s-150):s+25].strip()}\n")
    out.write("  TEXT: "+r['text'].replace('\n',' ')+"\n")
out.close()
tot=sum(len(R[k]['text']) for k in ks if k in R); print(tot)
