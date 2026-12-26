import json,re,sys
rows=[json.loads(l) for l in open("D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl",encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
pos=[r for r in en if r["n"].startswith("P")]; neg=[r for r in en if r["n"].startswith("N")]
S={
"creepy fear tension broad (28/59)":r"creep\w*|\bfear\w*|\btense\b|tension|scary|\bscare[sd]?\b|horror|unsettl\w*|eerie|disturb\w*|frighten\w*",
"sound music broad (16/42)":r"\bsounds?\b|music|soundtrack|audio|\bost\b",
"crash bug broad (14/8)":r"crash\w*|\bbug(s|gy)?\b|glitch\w*|freez\w*",
"atmosphere broad (34/55)":r"atmosph\w*|\bmood\b|ambian\w*|ambien\w*",
"look (51/63)":r"graphics|visual\w*|\blooks?\b|\bart\b|art style|aesthetic\w*|beautiful",
}
for k,p in S.items():
    a=sum(bool(re.search(p,r["text"],re.I)) for r in neg); b=sum(bool(re.search(p,r["text"],re.I)) for r in pos)
    print(f"{k:36s} neg {100*a/len(neg):4.1f}%  pos {100*b/len(pos):4.1f}%")
