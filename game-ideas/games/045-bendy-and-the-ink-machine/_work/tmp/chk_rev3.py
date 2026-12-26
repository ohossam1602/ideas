import json, sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl',encoding='utf-8')]
neg={int(r['n'][1:]):r for r in R if r['kind']=='negative' and r.get('n')}
i=1
for s in [111,114,120,136,137,166,146,151]:
    print(s, 'N%d-N%d'%(i,i+s-1), neg[i]['date'], neg[i+s-1]['date']); i+=s
rest=[neg[k]['date'] for k in range(i, max(neg)+1) if k in neg]
print('left out: N%d-N%d'%(i,max(neg)), len(rest), min(rest), max(rest))
for k in [1,111,112,225,226,345,346,481,482,618,619,784,785,930,931,1081,1082,1098]:
    print(k, neg[k]['date'])
