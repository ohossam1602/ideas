import json,sys
sys.path.insert(0,"/home/claude/gmwork/games/069-gang-beasts/_work/tmp")
import tot
f=tot.fin
R={}
for l in open(tot.B+"reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"): R[r["n"]]=r
d13=f("D1")|f("D3"); al=d13|f("D2")
print("D1|D3",len(d13),tot.per(d13,"N")); print("D1|2|3",len(al),tot.per(al,"N"))
print("D4|5",len(f("D4")|f("D5")))
ref={n for n in range(1,1001) if R[f"N{n}"].get("refunded")}
print("ref",len(ref),"conn/lag/fr",len(ref&al),"incl28",len(ref&(al|f("D28"))),"ctrl",len(ref&f("D6")),"price",len(ref&f("D7")),"D11",len(ref&f("D11")))
for k in ("D1","D2","D3","D5","D6"):
    from collections import Counter
    print(k,Counter(R[f"N{n}"]["language"] for n in f(k)).most_common(9))
print("allN",Counter(R[f"N{n}"]["language"] for n in range(1,1001)).most_common(12))
un=set(range(1,1001))
for i in range(1,29): un-=f(f"D{i}")
print("no point",len(un),sorted(un))
print("L4 shares",[round(100*a/b) for a,b in zip(tot.per(f("L4"),"P"),[172,194,224,292,116])])
for k in ("D3","D5","D8","D19","D10"): print(k,[round(100*a/b) for a,b in zip(tot.per(f(k),"N"),[127,229,242,277,125])])
print("climb both",len(f("L14")))
