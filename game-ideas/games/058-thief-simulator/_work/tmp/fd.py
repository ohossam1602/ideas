import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
w=int(sys.argv[2])
for p in sys.argv[3:]:
    print('=====',p)
    for r in R:
        t=' '.join(r['text'].split())
        last=-1
        for m in re.finditer(p,t,re.I):
            if m.start()<last: continue
            last=m.end()+w
            print(r['n'],r['date'][:7],r['language'][:5],'|',t[max(0,m.start()-w):m.end()+w])
