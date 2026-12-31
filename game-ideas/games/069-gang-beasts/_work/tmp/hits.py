import json,sys,re
sys.path.insert(0,"/home/claude/gmwork/games/069-gang-beasts/_work/tmp")
from topics import T
R=[json.loads(l) for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl")]
def go(k,half=None):
    h,p=T[k]; h=half or h; pat=re.compile(p,re.I); o=[]
    for r in R:
        n=r.get("n") or ""
        if not n.startswith(h): continue
        t=re.sub(r"\s+"," ",r["text"]); m=pat.search(t)
        if m:o.append((n,t,m,len(pat.findall(t))))
    return o
if __name__=="__main__":
    if sys.argv[1]=="count":
        for k in T: print(k,"N",len(go(k,"N")),"P",len(go(k,"P")))
    else:
        w=int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else 9999
        for k in T:
            if k.startswith(sys.argv[1]+" "):
                for n,t,m,c in go(k)[a:b]: print(n,t[max(0,m.start()-w):m.end()+w])
