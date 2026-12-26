import json,re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'[^a-z0-9]+','',s.lower().replace('’',"'"))
N=[(r,norm(r['text'])) for r in rows]
for f in sorted(glob.glob('0*.md')+glob.glob('1*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        if not re.search(r'vote|helpful',l): continue
        parts=re.split(r'(\d[\d,]*)\s*(?:helpful )?votes?',l)
        for m in re.finditer(r'"([^"]{8,})"',l):
            q=norm(m.group(1))
            hits=[(r['n'],r['helpful']) for r,t in N if q and q in t]
            if hits:
                near=l[m.end():m.end()+60]
                print(f[:2],i,'|',m.group(1)[:50],'| hits',hits[:3],'| line has',re.findall(r'(\d[\d,]*)\s*(?:helpful )?votes?|(\d+) people',l)[:4])
