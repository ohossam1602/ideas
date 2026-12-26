import sys,json,re
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
place=re.compile(r"\b(mine|mines|mineshaft|cave|caves|cavern|caverns|tunnel|tunnels|underground|minas?|cavernas?|cuevas?|mina|höhle\w*|minen\w*|mine[- ]?shaft\w*|bergwerk|stollen|grotte[s]?|kopalni\w*|jaskini\w*|maden|mağara\w*)\b|шахт|пещер|矿|洞|광산|동굴|鉱山|洞窟",re.I)
share=re.compile(r"(\d{1,3}\s?%)|\bhalf\b|\bthird\b|\bquarter\b|Hälfte|halb\w*|Drittel|mitad|metade|tercio|terço|tiers|moitié|połow|yarısı|половин|треть|一半|三分之|半分|절반",re.I)
for l in open("reviews/raw.jsonl",encoding="utf-8",errors="replace"):
    d=json.loads(l); t=d.get("text") or ""
    n=d.get("n")
    if not n: continue
    for m in share.finditer(t):
        seg=t[max(0,m.start()-160):m.end()+160]
        if place.search(seg):
            print(n,"|",seg.replace("\n"," ").encode("utf-8","replace").decode("utf-8"));break
