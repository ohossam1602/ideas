import json,re,glob
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=r.get('text','')
norm=lambda s:re.sub(r"[^0-9a-zа-яёіїє\u3040-\u9fff\uac00-\ud7a3]","",s.lower().replace("’","'"))
for f in sorted(glob.glob('../0*.md')+glob.glob('../1[01]*.md')):
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{8,})"[^"]{0,60}?\(([^)]*?\b[NP]\d{1,3}\b[^)]*)\)',line):
            q=m.group(1); ids=re.findall(r'\b[NP]\d{1,3}\b',m.group(2))
            parts=[p for p in re.split(r"\.\.\.|…",q) if len(norm(p))>5]
            ok=any(all(norm(p) in norm(R.get(i,'')) for p in parts) for i in ids)
            if not ok: print(f[3:],ln,ids,'|',q[:110])
