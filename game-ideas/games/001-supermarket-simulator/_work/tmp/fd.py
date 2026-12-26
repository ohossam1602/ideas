# fd.py "regex" [width] [N|P] : reviews whose text matches, with a snippet
import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl'
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 160
k=sys.argv[3] if len(sys.argv)>3 else ''
c=0
for l in open(R,encoding='utf-8'):
    j=json.loads(l)
    if k and j['n'][0]!=k: continue
    t=j['text'].replace('\n',' / ')
    m=rx.search(t)
    if m:
        c+=1; a=max(0,m.start()-w//2); print(f"{j['n']} [{j['language'][:5]}] ...{t[a:m.end()+w//2]}")
print('matches:',c)
