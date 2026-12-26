# usage: rv.py REGEX [kind] [width] : prints places in the reviews
import json,re,io,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(sys.argv[1],re.I)
kind=sys.argv[2] if len(sys.argv)>2 else ''
w=int(sys.argv[3]) if len(sys.argv)>3 else 130
n=0
for r in rows:
    if kind and not r['n'].startswith(kind): continue
    m=pat.search(r['text'])
    if m:
        n+=1
        s=m.start(); t=r['text'].replace('\n',' / ')
        print(r['n'],'h',r['helpful'],'t',r['hours_then'],r['language'][:3],r['date'],'|',t[max(0,s-w):s+w+40])
print('COUNT',n)
