import sys,os,json,re
here=os.path.dirname(os.path.abspath(__file__))
rows=[json.loads(l) for l in open(os.path.join(here,'..','reviews','raw.jsonl'),encoding='utf-8') if l.strip()]
pat=re.compile(sys.argv[1],re.I)
width=int(sys.argv[2]) if len(sys.argv)>2 else 200
for r in rows:
    t=r['text'].replace('\n',' ')
    for m in pat.finditer(t):
        a=max(0,m.start()-width); print(r['n'],'|',t[a:m.end()+width]); break
