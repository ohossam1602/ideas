import json,re,sys
L=[json.loads(l) for l in open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl')]
w=int(sys.argv[1])
for p in sys.argv[2:]:
    R=re.compile(p,re.I); h=[(r,m) for r in L for m in [R.search(r['text'])] if m]
    print(f'## {p}  N={sum(r["kind"]=="negative" for r,_ in h)} P={sum(r["kind"]!="negative" for r,_ in h)}')
    for r,m in h[:400]:
        t=r['text'].replace('\n',' ');print('  ',r['n'],r['date'][2:7],t[max(0,m.start()-w):m.end()+w])
