import json,collections,statistics as s
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8')]
print(len(R), collections.Counter(d['kind'] for d in R))
for k in ('N','P'):
    X=[d for d in R if (d['n'] or '').startswith(k)]
    print(k,len(X),'EA',sum(bool(d['early_access']) for d in X),'refunded',sum(bool(d['refunded']) for d in X),
      'median then',s.median([d['hours_then'] or 0 for d in X]),'total',s.median([d['hours_total'] or 0 for d in X]),
      collections.Counter(d['language'] for d in X).most_common(6), min(d['date'] for d in X),max(d['date'] for d in X))
Y=[d for d in R if not d['n']]
print('no number',len(Y), [ (d['kind'],d['refunded']) for d in Y][:9])
for n in ('N18','N24','N210','N311','P148','P761','P827'):
    d=[x for x in R if x['n']==n][0]; print(n,d['helpful'],d['date'],d['hours_total'])
print(collections.Counter(d['language'] for d in R).most_common(8))
