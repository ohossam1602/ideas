import json,re,sys,io,glob,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/'
rv={}
for l in open(R+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rv[r['n']]=r
for f in sorted(glob.glob(R+'*.md')):
    t=open(f,encoding='utf-8').read(); b=os.path.basename(f)[:2]
    for m in re.finditer(r'([NP]\d{1,4}),? ?([^()|]{0,60}?)(\d[\d,\.]*) (hours|helpful|votes|readers)',t):
        n=m.group(1)
        if n not in rv: continue
        r=rv[n]; v=float(m.group(3).replace(',',''))
        if m.group(4)=='hours':
            ok=abs(v-float(r['hours_then']))<=1; w=f"then {r['hours_then']} total {r['hours_total']}"
        else:
            ok=abs(v-float(r['helpful']))<1; w=f"helpful {r['helpful']}"
        print(b,'ok ' if ok else 'XX ',n,'|',m.group(0)[:90],'|',w)
