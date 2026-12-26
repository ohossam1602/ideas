# rv.py N38 P69 ...  -> full reviews;   rv.py -f "regex" [width] -> places in reviews and developer answers
import json,sys,re
R='D:/Omar Games/games/014-firefighting-simulator-the-squad/_work/reviews/raw.jsonl'
rows=[json.loads(l) for l in open(R,encoding='utf-8')]
a=sys.argv[1:]
if a[0]=='-f':
    rx=re.compile(a[1],re.I|re.S); w=int(a[2]) if len(a)>2 else 110
    pos=neg=0
    for r in rows:
        for fld in ('text','developer_answer'):
            t=r.get(fld) or ''
            ms=list(rx.finditer(t))
            if ms:
                if fld=='text':
                    if r['kind']=='positive': pos+=1
                    else: neg+=1
                m=ms[0]
                s=t[max(0,m.start()-w):m.end()+w].replace('\n',' / ')
                print(f"{r['n']} {r['date']} {'DEV ' if fld!='text' else ''}h{r['hours_then']}/{r['hours_total']} +{r['helpful']} x{len(ms)}: …{s}…")
    print('reviews: neg',neg,'pos',pos)
else:
    for r in rows:
        if r['n'] in a:
            print('=====',r['n'],r['date'],r['language'],'hours',r['hours_then'],r['hours_total'],'helpful',r['helpful'])
            print(r['text'])
            if r.get('developer_answer'): print('--- DEV:',r['developer_answer'])
