import re,json,glob
R={}
for line in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(line); R[d['n']]=d
def norm(s):
    s=s.lower().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    s=re.sub(r'\[/?[a-z0-9=*]+\]',' ',s)
    s=re.sub(r'\s+',' ',s)
    return s.strip()
bad=[];ok=0
files=sorted(glob.glob('../[01]*.md'))
pat=re.compile(r'"([^"\n]{12,400})"(?:[^()"\n]{0,60})\(([^()\n]*?\b[PN]\d{1,4}\b[^()\n]*)\)')
for f in files:
    t=open(f,encoding='utf-8').read()
    for m in pat.finditer(t):
        q=m.group(1); refs=re.findall(r'\b([PN]\d{1,4})\b',m.group(2))
        if not refs: continue
        nq=norm(q)
        parts=[p.strip(' .,!?;:') for p in re.split(r'\.\.\.|…',nq) if len(p.strip(' .,!?;:'))>3]
        found=False
        for r in refs:
            if r in R:
                tx=norm(R[r]['text'])
                if all(p in tx for p in parts): found=True
        if found: ok+=1
        else: bad.append((f[3:5],refs,q[:110]))
print("ok",ok,"bad",len(bad))
for b in bad: print(b)

print("---- table rows and reference-before-quote")
bad=[];ok=0
for f in files:
    for line in open(f,encoding='utf-8'):
        qs=re.findall(r'"([^"\n]{12,400})"',line)
        refs=re.findall(r'\b([PN]\d{1,4})\b',line)
        if not qs or not refs: continue
        for q in qs:
            nq=norm(q)
            parts=[p.strip(' .,!?;:') for p in re.split(r'\.\.\.|…',nq) if len(p.strip(' .,!?;:'))>3]
            hit=[r for r in refs if r in R and all(p in norm(R[r]['text']) for p in parts)]
            if hit: ok+=1
            else:
                # find which review holds it
                who=[n for n,d in R.items() if all(p in norm(d['text']) for p in parts)][:3]
                if who: bad.append((f[3:5],refs[:6],who,q[:90]))
print("ok",ok,"suspect",len(bad))
for b in bad: print(b)
