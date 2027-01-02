import json,re,glob,os
os.chdir('/home/user/gmwork/games/040-little-nightmares-ii')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
norm=lambda s: re.sub(r'[^a-z0-9а-я\u3040-\u9fff]+','',s.lower())
N=[(r,norm(r['text'])) for r in rows]
pages=[(os.path.basename(f),norm(open(f,encoding='utf-8').read())) for f in glob.glob('_work/pages/*.txt')+glob.glob('_work/steam/*.md')]
for f in sorted(glob.glob('0[0-9]*.md')+glob.glob('1[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{6,})"',l):
            parts=[norm(x) for x in re.split(r'\.\.\.|…',m.group(1))]
            parts=[p for p in parts if len(p)>5]
            if not parts: continue
            h=[(r['n'],r['helpful'],r['date'][:7]) for r,t in N if all(p in t for p in parts)]
            g=[a[:38] for a,t in pages if all(p in t for p in parts)]
            v=re.findall(r'(\d+) (?:helpful )?votes?|(\d+) people',l)
            print(f[:2],i,'|',m.group(1)[:95],'|',h[:5],'|' if h else '| PAGES '+str(g[:3]), v if v else '')
