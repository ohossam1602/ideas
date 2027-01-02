import json,re,sys
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
# args: ids,comma  regex width
ids=sys.argv[1].split(','); rx=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 and sys.argv[2] else None
w=int(sys.argv[3]) if len(sys.argv)>3 else 150
for i in ids:
    r=rows[i]; t=r['text'].replace('\n',' ')
    h='%s %s %s v%d'%(i,r['date'],r['language'],r['helpful'])
    ms=list(rx.finditer(t)) if rx else []
    if ms:
        last=-1; out=[]
        for m in ms:
            if m.start()<last: continue
            out.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
            if len(out)>=4: break
        print(h,'|',' [..] '.join(out))
    else: print(h,'| NOHIT |',t[:2*w])
