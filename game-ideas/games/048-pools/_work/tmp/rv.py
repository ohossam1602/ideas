import json,sys,re
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
def show(n,cut=900):
    d=R[n]
    print(f"[{n} | {d['date']} | {d['language']} | {d['hours_total']}h | helpful {d['helpful']}] {d['text'][:cut]}".replace('\n',' / '))
    if d['developer_answer']: print('   DEV:',d['developer_answer'][:200].replace('\n',' '))
if sys.argv[1]=='show':
    cut=int(sys.argv[2])
    for n in sys.argv[3:]: show(n,cut)
elif sys.argv[1]=='find':
    kind=sys.argv[2]; pat=re.compile(sys.argv[3],re.I); cut=int(sys.argv[4])
    for n,d in R.items():
        if (kind=='all' or d['kind']==kind):
            m=pat.search(d['text'])
            if m:
                t=d['text']; s=max(0,m.start()-cut//2)
                print(f"[{n}|{d['date'][:7]}] ...{t[s:s+cut]}".replace('\n',' / '))
