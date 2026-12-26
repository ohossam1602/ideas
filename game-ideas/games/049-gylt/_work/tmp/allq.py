import json,re,glob,os
def norm(s): return ' '.join(re.sub(r'[^\w]+',' ',s.lower().replace('’',"'").replace("'",''),flags=re.U).split())
corpus=[]
for p in glob.glob('_work/pages/*.txt')+glob.glob('_work/steam/*.md')+glob.glob('_work/steam/*.json'):
    corpus.append(norm(open(p,encoding='utf-8',errors='replace').read()))
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    corpus.append(norm(json.loads(l)['text']))
big=' ||| '.join(corpus)
seen=set()
for f in sorted(glob.glob('*.md')):
    for n,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{2,400}?)"|“([^”]{2,400}?)”',line):
            q=m.group(1) or m.group(2)
            parts=[norm(x) for x in re.split(r'\.\.\.|…',q) if norm(x)]
            if not parts: continue
            if all((' '+p+' ') in (' '+big+' ') for p in parts): continue
            ctx=line[max(0,m.start()-70):m.end()+60].strip()
            print(f"{f[:2]}:{n}| {q[:90]!r} || {ctx[:200]}")
