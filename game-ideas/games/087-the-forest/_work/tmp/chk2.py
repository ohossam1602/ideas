import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl'):
    d=json.loads(l); R[d['n']]=d
mode=sys.argv[1]
if mode=='p':
    for a in sys.argv[2:]:
        d=R[a]; print('==',a,{k:v for k,v in d.items() if k not in('n','text','review')},'\n',d.get('text') or d.get('review'),'\n')
elif mode=='s':
    w=int(sys.argv[2])
    for pat in sys.argv[3:]:
        print('#####',pat)
        for n,d in R.items():
            t=d.get('text') or d.get('review') or ''
            for m in list(re.finditer(pat,t,re.I))[:3]:
                print(n,'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
