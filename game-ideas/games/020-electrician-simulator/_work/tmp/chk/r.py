import json,sys,re,random
R={}
for l in open('D:/Omar Games/games/020-electrician-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
def show(n,m=700,dev=False):
    d=R.get(n)
    if not d: print(n,'NOT FOUND'); return
    t=d['text'].replace('\n',' ')
    print(f"== {n} {d['date']} {d['language']} h_then={d['hours_then']} h_tot={d['hours_total']} votes={d['helpful']} | {t[:m]}{'...' if len(t)>m else ''}")
    if dev and d.get('developer_answer'): print('   DEV:',d['developer_answer'].replace('\n',' ')[:500])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='ids':
        m=int(sys.argv[3]); 
        for n in sys.argv[2].split(','): show(n,m,'dev' in sys.argv[4:])
    elif a=='find':
        pat=re.compile(sys.argv[2],re.I); m=int(sys.argv[3]); lim=int(sys.argv[4]); side=sys.argv[5] if len(sys.argv)>5 else ''
        hits=[n for n,d in R.items() if pat.search(d['text']) and (not side or d['kind'].startswith(side))]
        print(len(hits),'hits', ' '.join(hits[:400]))
        for n in hits[:lim]:
            d=R[n]; t=d['text'].replace('\n',' '); x=pat.search(t)
            s=max(0,x.start()-m//2) if x else 0
            print(f"== {n} {d['date']} {d['language']} v={d['helpful']} h={d['hours_total']} | {t[s:s+m]}")
