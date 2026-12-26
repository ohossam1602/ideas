import json, re, statistics as st
P = r"D:/Omar Games/games/054-granny/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
pos = [r for r in R if r["kind"]=="positive"]; neg=[r for r in R if r["kind"]=="negative"]
def words(t): return len(t.split())
def usable(r):
    t=r["text"].strip()
    return len(t.split())>=2
print("n", len(R), len(pos), len(neg))
for name, S in (("pos",pos),("neg",neg)):
    ht=[r["hours_total"] for r in S]; hw=[r["hours_then"] for r in S]
    print(name, "median total", st.median(ht), "median then", st.median(hw), ">20h total %.2f" % (sum(h>20 for h in ht)/len(S)), ">100h %.3f" % (sum(h>100 for h in ht)/len(S)), "max", max(ht))
    print(name, ">20h then %.2f" % (sum(h>20 for h in hw)/len(S)), "refunded", sum(r["refunded"] for r in S))
# language count
from collections import Counter
c=Counter(r["language"] for r in R); print("languages", len(c), c.most_common(30))
# word counts (CJK counted by characters/2)
def wc(t):
    cjk=len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7a3]", t))
    rest=re.sub(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7a3]"," ",t)
    return len(rest.split()) + cjk//2
for name,S in (("pos",pos),("neg",neg)):
    T=[r for r in S if usable(r)]
    print(name,"usable(2+words)",len(T),"<20 words %.2f"%(sum(wc(r["text"])<20 for r in T)/len(T)),"<12 words %.2f"%(sum(wc(r["text"])<12 for r in T)/len(T)))
    T2=[r for r in S]
    print(name,"of all","<20 %.2f"%(sum(wc(r["text"])<20 for r in T2)/len(T2)),"<12 %.2f"%(sum(wc(r["text"])<12 for r in T2)/len(T2)))
# scary words in positive
sc=re.compile(r"scar|tense|tension|creep|страш|пуга|жутк|assust|medo|terror|miedo|susto|strasz|bać|korku|grusel|gruselig|恐怖|吓|무서|공포",re.I)
T=[r for r in pos if usable(r)]
print("pos scary share %.3f of usable, %.3f of all" % (sum(bool(sc.search(r["text"])) for r in T)/len(T), sum(bool(sc.search(r["text"])) for r in pos)/len(pos)))
en=[r for r in T if r["language"]=="english"]
print("english scary share %.3f (%d/%d)"%(sum(bool(re.search(r"scar|tense|tension|creep",r["text"],re.I)) for r in en)/len(en), sum(bool(re.search(r"scar|tense|tension|creep",r["text"],re.I)) for r in en), len(en)))
print("---- extra")
ns=sorted(int(r["n"][1:]) for r in neg); ps=sorted(int(r["n"][1:]) for r in pos)
print("neg n range",ns[0],ns[-1],"missing",[i for i in range(1,ns[-1]+1) if i not in set(ns)][:20])
print("pos n range",ps[0],ps[-1])
T=[r for r in neg if usable(r)]
print("neg usable refunded", sum(r["refunded"] for r in T), "all neg refunded", sum(r["refunded"] for r in neg))
print("neg median then usable", st.median([r["hours_then"] for r in T]), "median total usable", st.median([r["hours_total"] for r in T]))
