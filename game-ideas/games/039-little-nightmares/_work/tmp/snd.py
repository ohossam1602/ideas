import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open(sys.argv[1],encoding="utf-8")]
pats={"heartbeat":r"heart ?beat|heartbeats","headphones":r"headphone|earphone|headset","humming":r"\bhum(s|ming|med)?\b|lullaby|nursery","creak":r"creak|floorboard|squeak","footsteps":r"foot ?steps?","silence":r"silen(ce|t)","music box":r"music ?box","vibration":r"vibrat|rumble","soundtrack":r"soundtrack|ost\b|score\b","chopping/chewing":r"chop|chew|slurp|munch|breath"}
for k,p in pats.items():
    n=[r for r in rows if r["language"]=="english" and re.search(p,r["text"],re.I)]
    a=[r["n"] for r in n if r["n"].startswith("N")]; b=[r["n"] for r in n if r["n"].startswith("P")]
    print(f"{k}: neg {len(a)} pos {len(b)}", a[:12], b[:18])
if len(sys.argv)>2:
    p=re.compile(sys.argv[2],re.I)
    for r in rows:
        if r["language"]!="english": continue
        for m in p.finditer(r["text"]):
            s=max(0,m.start()-110); e=min(len(r["text"]),m.end()+130)
            print("  ",r["n"],r["helpful"],"|",r["text"][s:e].replace("\n"," "))
            break
