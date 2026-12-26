import sys,json,statistics as st,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf-8')]
for k in ('negative','positive'):
    r=[x for x in rows if x['kind']==k]
    print(k,len(r),'with text',sum(1 for x in r if (x.get('text') or '').strip()))
    print(' median hours then',st.median(x['hours_then'] for x in r),'total',st.median(x['hours_total'] for x in r))
    print(' under 2h',sum(1 for x in r if x['hours_total']<2),' 2-4',sum(1 for x in r if 2<=x['hours_total']<4),' 4-7',sum(1 for x in r if 4<=x['hours_total']<7),' 7-12',sum(1 for x in r if 7<=x['hours_total']<12),' 12+',sum(1 for x in r if x['hours_total']>=12))
    print(' refunded',sum(1 for x in r if x['refunded']),'free',sum(1 for x in r if x['free']))
    c=collections.Counter(x['language'] for x in r); print(' lang',c.most_common(30))
    c=collections.Counter(x['date'][:4] for x in r); print(' year',sorted(c.items()))
    print(' top helpful',[(x['n'],x['helpful']) for x in sorted(r,key=lambda x:-x['helpful'])[:18]])
