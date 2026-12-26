import json,re
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\W+','',s.lower())
NT={r['n']:norm(r['text']) for r in R}
top=sorted(R,key=lambda r:-r['helpful'])[:5]
print('top',[(r['n'],r['helpful'],r['date']) for r in top])
for f in ['01-gameplay.md','05-story-and-characters.md','08-what-players-liked.md','09-what-players-disliked.md','11-how-ours-could-be-better.md']:
    for i,line in enumerate(open(f,encoding='utf-8')):
        for m in re.finditer(r'(\d+) (helpful|found (it )?helpful|votes)',line):
            h=int(m.group(1))
            cands=[r for r in R if r['helpful']==h]
            quotes=re.findall(r'["\u201c]([^"\u201d]{12,})["\u201d]',line)
            hit=[r['n'] for r in cands for q in quotes if norm(q)[:40] in NT[r['n']]]
            print(f[:2],i+1,h,'->',sorted(set(hit)) or ('NO MATCH',[r['n'] for r in cands][:6]))
