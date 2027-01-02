# print every review (whole text) in which two patterns stand near each other
import json,re,sys
pat=re.compile(sys.argv[1],re.I|re.S); w=int(sys.argv[2])
for l in open('/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); t=d.get('text') or ''
    for m in list(pat.finditer(t))[:2]:
        print(d['n'],d['language'],d['hours_then'],'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
