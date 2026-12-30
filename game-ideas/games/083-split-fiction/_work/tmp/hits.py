import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/083-split-fiction/_work/reviews/raw.jsonl',encoding='utf8')]
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2])
for d in R:
    t=' '.join(d['text'].split()); ms=list(rx.finditer(t))
    if ms:
        out=[];last=-1
        for m in ms:
            if m.start()<last: continue
            out.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
            if len(out)>=2: break
        print(d['n'],d['language'][:3],' // '.join(out))
