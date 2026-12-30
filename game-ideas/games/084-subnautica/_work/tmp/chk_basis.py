import json,statistics
R=[json.loads(l) for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8')]
for k in 'NP':
    r=[d for d in R if (d.get('n') or '').startswith(k)]
    b=[d for d in r if d['date']<'2018-01-23']; a=[d for d in r if d['date']>='2018-01-23']
    print(k,len(r),'before',len(b),'after',len(a),'flag ea',sum(d['early_access'] for d in r), 'median h',statistics.median([d['hours_then'] or 0 for d in r]),'after',statistics.median([d['hours_then'] or 0 for d in a]), min(d['date'] for d in r),max(d['date'] for d in r))
import collections
print(collections.Counter(d['language'] for d in R if d.get('n')).most_common(8))
