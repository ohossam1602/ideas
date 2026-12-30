import json,sys,re
d={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
n,pat=sys.argv[1],sys.argv[2]
t=d[n]['text']; print('###',n,d[n]['kind'],d[n]['date'],d[n]['language'],len(t))
last=-1
for m in re.finditer(pat,t,re.I):
    if m.start()<last: continue
    print(' ..',t[max(0,m.start()-250):m.end()+350].replace('\n',' / ')); last=m.end()+350
