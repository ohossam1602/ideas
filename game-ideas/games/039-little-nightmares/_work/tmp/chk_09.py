import json,re,sys
rows=[json.loads(l) for l in open("D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl",encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
pos=[r for r in en if r["n"].startswith("P")]; neg=[r for r in en if r["n"].startswith("N")]
S={
"controls (49/29)":r"\bcontrol(s|ler)?\b|clunky",
"depth camera perspective (25/21)":r"\bdepth\b|\bcamera\b|perspective",
"short price sale (35/49)":r"\bshort\b|\bprice[sd]?\b|\bsale\b",
"checkpoint save (16/6)":r"check ?points?|\bsaves?\b|\bsaving\b",
"crash bug (14/8)":r"\bcrash\w*|\bbug(s|gy)?\b",
"trial and error (6/1)":r"trial.and.error",
"boring tedious repetitive (16/4)":r"bor(ing|ed)\b|tedious|repetiti\w*",
"atmosphere (34/55)":r"atmosph\w*",
"sound music (16/42)":r"\bsounds?\b|\bmusic\w*|soundtrack",
"story ending (33/56)":r"story|\bending\b",
"creepy fear tension (28/59)":r"creepy|\bfear\w*|\btense\b|tension",
"puzzle (32/42)":r"puzzl\w*",
}
for k,p in S.items():
    a=sum(bool(re.search(p,r["text"],re.I)) for r in neg); b=sum(bool(re.search(p,r["text"],re.I)) for r in pos)
    print(f"{k:36s} neg {100*a/len(neg):4.1f}%  pos {100*b/len(pos):4.1f}%")
