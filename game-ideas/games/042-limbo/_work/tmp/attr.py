import json,re,glob,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rev={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    try: r=json.loads(line)
    except Exception: continue
    rev[r['n']]=r
def norm(s): return ' '.join(re.sub(r'[^\w]+',' ',s.lower().replace('’',"'")).split())
NT={k:norm(v['text']) for k,v in rev.items()}
for f in sorted(glob.glob('[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        nums=re.findall(r'\b([NP]\d{1,4})\b',l)
        if not nums: continue
        for q in re.findall(r'"([^"]{8,400})"',l):
            parts=[p for p in re.split(r'\.\.\.|…',q) if len(norm(p).split())>=3]
            if not parts: continue
            ok=[n for n in nums if all(norm(p) in NT.get(n,'') for p in parts)]
            if ok: continue
            found=[k for k,t in NT.items() if all(norm(p) in t for p in parts)][:4]
            tr='(translated)' if 'translated' in l else ''
            print(f"{f[:2]}:{i} cited {nums} | {q[:90]} | actually in {found} {tr}")
