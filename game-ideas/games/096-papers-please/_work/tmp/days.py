import re
out={}
for l in open("tmp/all.txt",encoding="utf-8"):
    if " " not in l: continue
    rid=l[1:l.index(" ")]
    if rid in("P178","P214","P722","P813","P530"): continue
    body=l.split("] ",1)[-1]
    for m in re.finditer(r"(?:day|día|dia|tag|jour|день|дня|gün|dzień)\s*#?(\d{1,2})\b|(\d{1,2})\s?(?:日目|일차|\. ?gün|\. Tag|-(?:й|ый|ой) день|th day)|第\s?(\d{1,2}|[一二三四五六七八九十]{1,3})\s?天",body,re.I):
        g=m[1] or m[2] or m[3]
        cn={"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10}
        if not g.isdigit():
            if g in cn: g=cn[g]
            elif g.startswith("十"): g=10+cn[g[1]]
            elif "十" in g: a,b=(g.split("十")+[""])[:2]; g=cn[a]*10+(cn[b] if b else 0)
            else: continue
        g=int(g)
        if 1<g<33: out.setdefault(g,[]).append((rid,body[max(0,m.start()-70):m.end()+110].strip()))
for g in sorted(out):
    print("##",g,len(out[g]))
    for r,t in out[g][:9]: print("  ",r,t)
