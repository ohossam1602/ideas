import json
d={}
for l in open('_work/reviews/raw.jsonl'):
    r=json.loads(l); d[r['n']]=r
t=' '.join(d['N261']['text'].split()); print(t[t.find('6. Community'):][:900]); 
t=' '.join(d['N94']['text'].split()); print(t[-900:])
