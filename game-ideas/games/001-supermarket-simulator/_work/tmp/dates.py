import re,sys,io,glob,os,json
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
news=open('_work/steam/news.md',encoding='utf-8').read()
posts=set(re.findall(r'^### (\d{4}-\d\d-\d\d)',news,re.M))
rv={json.loads(l)['date'] for l in open('_work/reviews/raw.jsonl',encoding='utf-8')}
seen={}
for f in sorted(glob.glob('*.md')):
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        for d in re.findall(r'\b(202[3-6]-\d\d-\d\d)\b',l):
            if d not in posts and d!='2026-12-25':
                seen.setdefault(d,[]).append(f"{f[:2]}:{i}")
for d in sorted(seen): print(d,'review-date' if d in rv else '', seen[d][:8])
