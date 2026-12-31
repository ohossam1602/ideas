import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/070-human-fall-flat/_work/reviews/raw.jsonl'):
    d=json.loads(l); rows[d['n']]=d
a=sys.argv[1:]
for n in a:
    k,_,r=n.partition(':')
    d=rows[k]; t=re.sub(r'\s+',' ',d['text'])
    s,e=0,6000
    if r: s,e=[int(x) for x in r.split('-')]
    print(f"{k} {d['date']} {d['language']} {d['helpful']}h len{len(t)}: {t[s:e]}\n")
