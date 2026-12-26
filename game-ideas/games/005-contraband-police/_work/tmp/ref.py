import json
r=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
neg=[x for x in r if x['kind']=='negative'];pos=[x for x in r if x['kind']=='positive']
print(len(neg),len(pos),'refunded neg',sum(x['refunded'] for x in neg),'pos',sum(x['refunded'] for x in pos))
