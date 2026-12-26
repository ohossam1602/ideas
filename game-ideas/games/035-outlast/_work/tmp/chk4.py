import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
rx=re.compile(r"alt ?[+ -]? ?tab|альт.?таб|tab(bed|bing)? out|minimi[sz]e|сверну|second monitor|multi.?monitor|dual monitor|two (monitors|screens)|black screen|чёрный экран|черный экран|freez|zawiesz|donuyor|dondu",re.I)
h=[r for r in R if r.get('text') and rx.search(r['text'])]
print(len(h))
import collections
print(sorted(collections.Counter(r['date'][:4] for r in h).items()))
for r in h:
    if r['date']>='2021':
        m=rx.search(r['text']); s=max(0,m.start()-150); print(r['n'],r['date'],r['text'][s:m.end()+150].replace('\n',' '))
