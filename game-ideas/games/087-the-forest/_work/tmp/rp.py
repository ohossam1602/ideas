import json,re,sys
# rp.py "regex" N1 P2 ... : windows of whole reviews; regex "" = whole text
w=int(sys.argv[1]); rx=sys.argv[2]; ids=sys.argv[3:]
import os
D={}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','reviews','raw.jsonl'),encoding='utf-8'):
    r=json.loads(l); D[r['n']]=r
for i in ids or D:
    t=D[i]['text'].replace('\n',' / ')
    if not rx:
        print(f"[{i} {D[i]['date']} {D[i]['language']}] {t[:w]}\n"); continue
    last=-1; out=[]
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
        out.append(t[a:b])
    if out: print(f"[{i} {D[i]['date']} {D[i]['language']}] "+" ... ".join(out[:8])+"\n")
