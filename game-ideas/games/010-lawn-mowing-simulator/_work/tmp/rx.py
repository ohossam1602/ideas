# read a review page fetched by gm: write texts without any author data, then remove the player numbers from the page
import sys, json, re, time
sys.stdout.reconfigure(encoding="utf-8")
src,dst=sys.argv[1],sys.argv[2]
t=open(src,encoding="utf-8").read()
i=t.index("{"); d=json.loads(t[i:],strict=False)
rs=d["response"].get("reviews",[])
rows=[]
for r in rs:
    a=r.get("author",{})
    rows.append((r.get("votes_up",0),time.strftime("%Y-%m-%d",time.gmtime(r["timestamp_created"])),r.get("language",""),round(a.get("playtime_at_review",0)/60,1),re.sub(r"\s+"," ",r.get("review",""))))
rows.sort(reverse=True)
with open(dst,"w",encoding="utf-8",newline="\n") as f:
    for k,(v,dt,l,h,x) in enumerate(rows,1): f.write(f"[{k} | {dt} | {l} | {h} h | votes {v}] {x}\n")
clean=re.sub(r'("steamid": ")\d+(")',r'\1\2',t)
open(src,"w",encoding="utf-8",newline="\n").write(clean)
print(len(rows),"reviews", len(re.findall("7656119",clean)),"numbers left")
