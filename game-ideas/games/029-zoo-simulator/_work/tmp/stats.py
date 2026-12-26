import json,re,statistics as st
from collections import Counter
rows=[json.loads(l) for l in open('D:/Omar Games/games/029-zoo-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind'].startswith('neg')];pos=[r for r in rows if r['kind'].startswith('pos')]
def words(t): return len(re.findall(r'\w+',t or ''))
print('all',len(rows),'pos',len(pos),'neg',len(neg))
print('with text(>=2 words) pos',sum(1 for r in pos if words(r['text'])>=2),'neg',sum(1 for r in neg if words(r['text'])>=2))
print('free pos',sum(1 for r in pos if r['free']),'neg',sum(1 for r in neg if r['free']))
print('refund pos',sum(1 for r in pos if r['refunded']),'neg',sum(1 for r in neg if r['refunded']),'median neg refund hours then',st.median([r['hours_then'] for r in neg if r['refunded']]))
t=[r['hours_total'] for r in rows]; print('median',st.median(t),'quart',st.quantiles(t,n=4),'max',max(t),'over20',sum(1 for x in t if x>20))
print('median pos',st.median([r['hours_total'] for r in pos]),'neg',st.median([r['hours_total'] for r in neg]))
c=Counter((str(r['date'])[:7],r['kind'][:3]) for r in rows); print(sorted(c.items()))
L=Counter(r['language'] for r in rows); print(len(L),L.most_common())
print('dev answers neg',sum(1 for r in neg if r.get('developer_answer')),'pos',sum(1 for r in pos if r.get('developer_answer')))
print('dates',min(str(r['date']) for r in rows),max(str(r['date']) for r in rows))
h=sorted(rows,key=lambda r:-int(r.get('helpful') or 0))[:5]; print([(r['n'],r['helpful']) for r in h])
