import json,re,sys
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def show(label,pat,n=2,w=130,limit=12):
    p=re.compile(pat,re.I)
    c=0
    print('=====',label)
    for r in rows:
        ms=list(p.finditer(r['text']))
        if ms:
            c+=1
            if c<=limit:
                m=ms[0]
                t=r['text']
                print(r['n'],r['date'],'free' if r['free'] else '', '|', t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
    print('  reviews matching:',c)
