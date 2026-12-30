import json,sys,time
R={}
for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d.get('n'): R[d['n']]=d
k=[x for x in R['N270'] if x!='text']; print(k)
for i in sys.argv[1:]:
    d=R[i]; print(i,{a:d[a] for a in ('date','timestamp_created','language','voted_up') if a in d})
