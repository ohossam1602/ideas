# r2.py N1:pattern:width ... prints the places around a pattern in single reviews
import json,re,sys
d={x['n']:x for x in map(json.loads,open('/home/claude/gmwork/games/103-firewatch/_work/reviews/raw.jsonl'))}
for a in sys.argv[1:]:
    p=a.split('@'); x=d[p[0]]; t=x['text'].replace('\n',' ')
    w=int(p[2]) if len(p)>2 else 250
    print('=====',p[0],x['date'],x['language'],len(t))
    if len(p)<2 or not p[1]: print(t[:w if len(p)>2 else 3000]); continue
    last=-1;c=0
    for m in re.finditer(p[1],t,re.I):
        if m.start()<last: continue
        print('  ..',t[max(0,m.start()-w):m.end()+w]); last=m.end()+w; c+=1
        if c>=5: break
