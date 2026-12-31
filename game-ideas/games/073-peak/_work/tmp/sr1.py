import json,sys,re
ids=sys.argv[2:]; mx=int(sys.argv[1])
R={}
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); R[r["n"]]=r
for i in ids:
    i,_,pat=i.partition("=")
    r=R[i]; t=r["text"].replace("\n"," / ")
    print("##",i,r["date"],r["language"],r["hours_then"],r["hours_total"],len(t))
    if len(t)<=mx: print(t)
    else:
        if pat:
            for m in re.finditer(pat,t,re.I): print("  ...",t[max(0,m.start()-300):m.end()+300])
        else: print(t[:mx],"[CUT]")
