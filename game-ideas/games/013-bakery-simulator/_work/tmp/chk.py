import json,sys,re
R={}
for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
def clean(t): return ' '.join(t.split())
def show(ids,width):
    for i in ids:
        d=R.get(i)
        if not d: print(i,'MISSING'); continue
        print(f"[{i} {d['date'][:10]} h={d['hours_then']} helpful={d['helpful']} {d['language']}] {clean(d['text'])[:width]}")
def find(pat,kind,limit,width):
    rx=re.compile(pat,re.I)
    hits=[n for n,d in R.items() if (kind=='all' or d['kind']==kind) and rx.search(d['text'])]
    print('HITS',len(hits),'kind',kind,'pattern',pat)
    for i in hits[:limit]:
        d=R[i]; t=clean(d['text']); m=rx.search(t); s=max(0,m.start()-width//2) if m else 0
        print(f"[{i} {d['date'][:7]} h={d['helpful']}] ..{t[s:s+width]}")
if __name__=='__main__':
    if sys.argv[1]=='show': show(sys.argv[3:],int(sys.argv[2]))
    else: find(sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
