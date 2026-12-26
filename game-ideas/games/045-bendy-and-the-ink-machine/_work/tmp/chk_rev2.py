import json, collections, re
R=[json.loads(l) for l in open('D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['kind']=='negative']
neg.sort(key=lambda r:r['date'])
print(len(neg), neg[0]['n'], neg[-1]['n'])
P=[('2017-04-01','2018-09-01'),('2018-09-01','2019-06-01'),('2019-06-01','2020-11-01'),('2020-11-01','2021-12-01'),('2021-12-01','2023-07-01'),('2023-07-01','2024-07-01'),('2024-07-01','2025-12-01'),('2025-12-01','2026-12-01'),('2026-12-01','2027-01-01')]
tot=0
for a,b in P:
    k=sum(1 for r in neg if a<=r['date']<b); tot+=k; print(a,b,k)
print('tot',tot)
# block sizes used in file 09
sizes=[111,114,120,136,137,166,146,151]
ordered=sorted(neg,key=lambda r:r['date'])
i=0
for s in sizes:
    blk=ordered[i:i+s]; i+=s
    print(s, blk[0]['date'], blk[-1]['date'])
print('left', len(ordered)-i, ordered[i]['date'] if i<len(ordered) else None, ordered[-1]['date'])
