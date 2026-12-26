import json,re,sys,statistics as st
sys.stdout.reconfigure(encoding="utf-8")
src=open('tmp/count.py',encoding='utf-8').read()
themes=eval('{'+src.split('themes={',1)[1].split('\n}',1)[0]+'}')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
bands=[(0,5),(5,15),(15,40),(40,100),(100,1e9)]
def h(r):
    try: return float(r['hours_then'])
    except: return None
for kind in('positive','negative'):
    rs=[r for r in rows if r['kind']==kind and r['language']=='english' and len(r['text'].split())>=8 and h(r) is not None]
    print(kind,len(rs),'median',st.median([h(r) for r in rs]))
    n=[len([r for r in rs if a<=h(r)<b]) for a,b in bands]; print('  band sizes <5,5-15,15-40,40-100,100+ :',n)
    for k,p in themes.items():
        m=[r for r in rs if re.search(p,r['text'],re.I)]
        if not m: continue
        s=[]
        for (a,b),tot in zip(bands,n):
            c=len([r for r in m if a<=h(r)<b]); s.append(f"{100*c/tot:3.0f}%" if tot else '-')
        print(f"  {k:20s} n={len(m):3d} median hours {st.median([h(r) for r in m]):6.1f} | {' '.join(s)}")
# all languages: hours of the review sample
for kind in('positive','negative'):
    x=sorted(h(r) for r in rows if r['kind']==kind and r['n'] and h(r) is not None)
    q=lambda f:x[int(f*len(x))]
    print(kind,'all languages usable',len(x),'quartiles',q(.25),q(.5),q(.75),'over 100h',sum(v>=100 for v in x),'under 2h',sum(v<2 for v in x))
