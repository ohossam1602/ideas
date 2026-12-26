import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
R='D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl'
rows=[json.loads(l) for l in open(R,encoding='utf-8')]
by={r['n']:r for r in rows}
def show(n,cut=600):
    r=by.get(n)
    if not r: print(n,'NOT FOUND'); return
    t=' '.join(r['text'].split())
    print(f"{n} [{r['date']} {r['hours_total']}h helpful={r['helpful']} {r['language']}] {t[:cut]}")
if sys.argv[1]=='show':
    cut=int(sys.argv[2])
    for n in sys.argv[3:]: show(n,cut)
elif sys.argv[1]=='grep':
    kind=sys.argv[2]; pat=re.compile(sys.argv[3],re.I); mx=int(sys.argv[4])
    hits=[r for r in rows if (kind=='all' or r['kind']==kind) and pat.search(r['text'])]
    print('HITS',len(hits),'of',sum(1 for r in rows if kind=='all' or r['kind']==kind))
    for r in hits[:mx]:
        t=' '.join(r['text'].split()); m=pat.search(t)
        s=m.start() if m else 0
        print(f"{r['n']} [{r['date'][:7]} h={r['helpful']}] ...{t[max(0,s-100):s+170]}")
