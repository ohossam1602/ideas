import json,re
P='/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl'
rows=[json.loads(l) for l in open(P,encoding='utf8')]
n=[r for r in rows if r['n'].startswith('N')]; p=[r for r in rows if r['n'].startswith('P')]
print(len(n),len(p),'refund',sum(r['refunded']=='True' for r in n))
print('before',sum(r['date']<'2025-09-18' for r in n),'since',sum(r['date']>='2025-09-18' for r in n),'since 27 Aug 26',sum(r['date']>='2026-08-27' for r in n))
h=sorted(float(r['hours_then']) for r in n); print('median',h[len(h)//2])
rx=re.compile(r'x-?box|ps ?[345]\b|play ?station|konsole|consol|switch\b|nintendo|platt?form|плейстейш|пс4|пс5|主机|手机|手游|スイッチ|콘솔|스위치|cross|кросс|クロス',re.I)
for r in n+p:
    t=' '.join(r['text'].split())
    ms=[m for m in rx.finditer(t)]
    if ms: print(r['n'],r['date'],'|',' … '.join(t[max(0,m.start()-60):m.end()+60] for m in ms[:3]))
