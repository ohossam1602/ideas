import json,re,glob,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rev={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    try: r=json.loads(line)
    except Exception as e: continue
    rev[r['n']]=r
print('reviews',len(rev), 'keys',list(next(iter(rev.values())).keys()))
cite={}
for f in sorted(glob.glob('[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.findall(r'\b([NP]\d{1,4})\b',l):
            cite.setdefault(m,[]).append((f[:2],i))
print('cited',len(cite))
miss=[c for c in cite if c not in rev]
print('missing',miss)
for c in sorted(cite,key=lambda x:(x[0],int(x[1:]))):
    r=rev.get(c)
    if not r: continue
    print(c,len(r['text']),r.get('lang') or r.get('language'),r.get('date'),r.get('helpful') or r.get('votes_up') or r.get('up'),cite[c])
