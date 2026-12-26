import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(sys.argv[1],re.I)
lang=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None
w=int(sys.argv[3]) if len(sys.argv)>3 else 160
n=0
for r in R:
    t=r.get('text') or ''
    if lang and r.get('language')!=lang: continue
    m=pat.search(t)
    if m:
        n+=1
        if n<=int(sys.argv[4] if len(sys.argv)>4 else 12):
            i=m.start()
            print(r.get('n'),r['kind'],r['date'],r['language'],'h',r.get('helpful'),'|',re.sub(r'\s+',' ',t[max(0,i-w):i+w]))
print('matches',n)
