import json,re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
def norm(s):
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('…','...')
    return re.sub(r'\s+',' ',s).strip().lower()
R=[json.loads(l) for l in open('D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl',encoding='utf-8')]
rv=norm(' || '.join(r.get('text') or '' for r in R))
pg=norm(' || '.join(open(f,encoding='utf-8').read() for f in glob.glob('D:/Omar Games/games/047-somerville/_work/pages/*.txt')+glob.glob('D:/Omar Games/games/047-somerville/_work/steam/*.md')))
miss=[]
for f in sorted(glob.glob('D:/Omar Games/games/047-somerville/*.md')):
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        for q in re.findall(r'(?<![\w=])"([^"]{3,}?)"(?![\w])',line):
            k=norm(q).strip(' .,!?;:')
            if len(k)<3: continue
            if k not in rv and k not in pg:
                miss.append((f.split('\\')[-1] if '\\' in f else f.split('/')[-1],ln,q))
for m in miss: print(m)
print(len(miss))
