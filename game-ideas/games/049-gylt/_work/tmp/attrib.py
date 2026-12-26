import json,re,glob,sys
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
idx={str(r['n']):r for r in rows if r['n']}
def norm(s): return re.sub(r'[^\w]+',' ',s.lower(),flags=re.U).strip()
bad=0; tot=0
for f in sorted(glob.glob('*.md')):
    txt=open(f,encoding='utf-8').read()
    for m in re.finditer(r'"([^"\n]{8,300}?)"\s*\(([^)\n]*?\b[PN]\d+[^)\n]*?)\)',txt):
        q,ref=m.group(1),m.group(2)
        keys=re.findall(r'\b[PN]\d+\b',ref)
        tot+=1
        if 'translated' in ref.lower(): continue
        parts=[norm(p) for p in re.split(r'\.\.\.|…',q) if norm(p)]
        ok=any(all(p in norm(idx[k]['text']) for p in parts) for k in keys if k in idx)
        if not ok: bad+=1; print(f,'|',q[:120],'|',ref)
print('checked',tot,'not matching',bad)
