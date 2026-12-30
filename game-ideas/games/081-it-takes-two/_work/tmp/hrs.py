import json
rows=[r for r in (json.loads(l) for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8')) if r.get('n')]
print(rows[0].keys())
for k in 'NP':
    h=sorted([float(r['hours_then'] or 0) for r in rows if r['n'][0]==k]); n=len(h)
    print(k,n,'median',h[n//2],'<2h',sum(x<2 for x in h),'<3h',sum(x<3 for x in h),'3-8',sum(3<=x<8 for x in h),'8-12',sum(8<=x<12 for x in h),'>=12',sum(x>=12 for x in h),'>=25',sum(x>=25 for x in h))
