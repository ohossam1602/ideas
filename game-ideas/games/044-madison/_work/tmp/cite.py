# for every quote in the manual that is followed by a review number: is the quote in THAT review?
import json,re,sys,glob,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/044-madison/'
rows={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def norm(s):
    s=s.lower()
    s=re.sub(r'[\u2018\u2019\u201c\u201d"\'`]','',s)
    s=re.sub(r'[^\w]+',' ',s)
    return s.strip()
tot=bad=0
for f in sorted(glob.glob(base+'*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        # quote "...." ... (N12
        for m in re.finditer(r'"([^"]{6,}?)"',line):
            q=m.group(1)
            tail=line[m.end():m.end()+140]
            c=re.search(r'\(([^)]*?\b[NP]\d{1,3}\b[^)]*)\)',tail)
            if not c: continue
            # only if the bracket comes before another quote
            before=tail[:c.start()]
            nums=re.findall(r'\b[NP]\d{1,3}\b',c.group(1))
            tot+=1
            parts=[p for p in re.split(r'\.\.\.|\u2026|\[[^\]]*\]',q) if len(norm(p))>3]
            ok=any(all(norm(p) in norm(rows[n]['text']) for p in parts) for n in nums if n in rows)
            if not ok:
                bad+=1
                print(os.path.basename(f),i,nums,'|',q[:200],'| after:',before[:60].strip())
print('quotes with a review number',tot,'not found in that review',bad)
