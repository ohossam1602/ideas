import sys,re,glob; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
P=r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/pages/"
def around(pat,fpat,before=2,after=2,maxn=3):
    for f in glob.glob(P+fpat):
        L=[l.strip() for l in open(f,encoding="utf-8",errors="replace") if l.strip()]
        n=0
        for i,l in enumerate(L):
            if re.search(pat,l,re.I):
                print("["+f.split("walkthrough-")[-1][:30]+"]"," / ".join(L[max(0,i-before):i+after+1])[:900]); n+=1
                if n>=maxn: break
print("== bait part4"); around(r"bait the monster","*troll-forest-part-4*",4,3)
print("== red part2"); around(r"red stuff","*troll-forest-part-2*",4,2)
print("== nacken end")
for fp in ["*naeckens-pond*","en-wikipedia-org-wiki-bramble*","indiegamesdevel*","gamesradar*bramble*"]:
    for f in glob.glob(P+fp):
        for l in open(f,encoding="utf-8",errors="replace"):
            for m in re.finditer(r"[^.]{0,160}(drown|lake|pond|into the water|waterfall|water spirit)[^.]{0,160}",l,re.I):
                s=m.group(0)
                if re.search(r"n[aä]cken|violin|he |him",s,re.I): print("["+f.split("/")[-1].split("\\")[-1][:40]+"]",s.strip()[:330])
print("== reviews")
for k in ["P327","P726","P515","N420","N386"]:
    print("--",k,by[k]["kind"],by[k]["text"].replace("\n"," ")[:1400])
