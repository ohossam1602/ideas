# every quote of 3+ words found in a review: show the review's data beside the manual's words
import json,re,io,sys,os,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
root='D:/Omar Games/games/027-pets-hotel/'
rows=[json.loads(l) for l in open(root+'_work/reviews/raw.jsonl',encoding='utf-8') if l.strip()]
pro=[json.loads(l) for l in open(root+'_work/reviews/prologue.jsonl',encoding='utf-8') if l.strip()]
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).lower()
R=[(r,norm(r['text'] or '')) for r in rows]; Q=[(r,norm(r['text'] or '')) for r in pro]
for f in sorted(glob.glob(root+'[01]*.md')):
    t=open(f,encoding='utf-8').read()
    for i,line in enumerate(t.split('\n'),1):
        for m in re.finditer(r'"([^"]{12,})"',line):
            q=norm(m.group(1)).strip(' .,!?')
            if len(q.split())<3: continue
            hit=[r for r,x in R if q in x]
            hq=[r for r,x in Q if q in x]
            if hit:
                r=hit[0]
                print(f"{os.path.basename(f)[:2]}:{i} «{m.group(1)[:70]}» -> {r['n']} {r['language'][:3]} {r['date']} {r['hours_then']}h (total {r['hours_total']}) helpful {r['helpful']} free {r['free']} refunded {r['refunded']} | MANUAL: {line[m.end():m.end()+75]}")
            elif hq:
                r=hq[0]
                print(f"{os.path.basename(f)[:2]}:{i} «{m.group(1)[:70]}» -> PROLOGUE {r['language'][:3]} {r['date']} {r['hours']}h helpful {r['helpful']} | MANUAL: {line[m.end():m.end()+75]}")
