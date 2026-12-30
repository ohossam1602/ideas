import json,re,sys
w=int(sys.argv[1])
for p in sys.argv[2:]:
    print('=====',p)
    for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
        r=json.loads(l)
        for m in re.finditer(p,r['text'],re.I):
            t=r['text']; print(r['n'],r['date'],'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' / '))
