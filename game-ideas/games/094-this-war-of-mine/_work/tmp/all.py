import json,re,sys
# all.py width max regex : every review that matches, short place
R=[json.loads(l) for l in open('/home/claude/gmwork/games/094-this-war-of-mine/_work/reviews/raw.jsonl',encoding='utf8')]
w=int(sys.argv[1]);mx=int(sys.argv[2]);rx=re.compile(sys.argv[3],re.I);c=0
for r in R:
    t=re.sub(r'\s+',' ',r['text']);m=rx.search(t)
    if m:
        c+=1
        if c<=mx: print(('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(r['n'])),r['date'][:7],'|',t[max(0,m.start()-w):m.end()+w])
print('HITS',c)
