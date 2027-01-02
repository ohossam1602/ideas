import json,re,sys
rows=[json.loads(l) for l in open("_work/reviews/raw.jsonl",encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
S={"pos":[r for r in en if r["n"][0]=="P"],"neg":[r for r in en if r["n"][0]=="N"],"allp":[r for r in rows if r["n"][0]=="P"],"alln":[r for r in rows if r["n"][0]=="N"]}
def hits(side,pat,w=60,show=True,maxn=3):
    h=[r for r in S[side] if re.search(pat,r["text"],re.I)]
    print(f"## {side} {len(h)}/{len(S[side])} = {100*len(h)/len(S[side]):.1f}%  /{pat}/")
    if show:
        for r in h:
            t=re.sub(r"\s+"," ",r["text"]); o=[]
            for m in list(re.finditer(pat,t,re.I))[:maxn]: o.append(t[max(0,m.start()-w):m.end()+w])
            print(r["n"],"|".join(o))
if __name__=="__main__":
    hits(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 60, (sys.argv[4] if len(sys.argv)>4 else "y")=="y")
