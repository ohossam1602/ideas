import json, sys, re, collections
R=[json.loads(l) for l in open('D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['kind']=='negative' and len(r['text'].split())>1]
print('neg with text', len(neg), 'all neg', sum(1 for r in R if r['kind']=='negative'))
c=collections.Counter(r['date'][:7] for r in neg)
print('neg per month 2026:', {k:v for k,v in sorted(c.items()) if k>='2025-12'})
# periods of file 09
def cnt(a,b): return sum(1 for r in neg if a<=r['date']<b)
P=[('2017-04-01','2018-09-01'),('2018-09-01','2019-06-01'),('2019-06-01','2020-11-01'),('2020-11-01','2021-12-01'),('2021-12-01','2023-07-01'),('2023-07-01','2024-07-01'),('2024-07-01','2025-12-01'),('2025-12-01','2026-12-01'),('2026-12-01','2027-01-01')]
for a,b in P: print(a,b,cnt(a,b))
import random
random.seed(45)
