import json,re,glob
txt=''.join(open(f).read() for f in sorted(glob.glob('reviews/*-??.txt')))
R=[json.loads(l) for l in open('reviews/raw.jsonl')]
print(len(txt))
parts={}
for m in re.finditer(r'^\[([NP]\d+) \|[^\]]*\] (.*?)(?=^\[[NP]\d+ \||\Z)',txt,re.S|re.M): parts[m[1]]=m[2].strip()
print(len(parts))
norm=lambda s:re.sub(r'\s+',' ',s).strip()
miss=[r['n'] for r in R if r['n'] not in parts]
print('missing',len(miss),miss[:20])
tot=0;out=[]
for r in R:
    t=norm(r['text']);p=parts.get(r['n'])
    if p is None: continue
    p=norm(p)
    q=re.sub(r'\s*(…|\.\.\.|\[.*?\])$','',p)
    if len(t)>len(q)+5: out.append((r['n'],len(t),len(q),p[-30:])); tot+=len(t)-len(q)
print(len(out),tot);print(out[:12]);print(max(x[2] for x in out))
