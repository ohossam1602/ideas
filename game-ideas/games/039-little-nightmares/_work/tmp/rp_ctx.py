import json,re,sys
d={}
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); d[r["n"]]=r
pat=sys.argv[1]; w=int(sys.argv[2])
for i in sys.argv[3:]:
    t=re.sub(r"\s+"," ",d[i]["text"]); ms=list(re.finditer(pat,t,re.I))[:4]
    print("==",i,d[i]["language"],len(t)); last=-1
    for m in ms:
        if m.start()<last: continue
        print("   ..",t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
