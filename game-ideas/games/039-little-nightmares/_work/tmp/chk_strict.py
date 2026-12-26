import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open("D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl",encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
pos=[r for r in en if r["n"].startswith("P")]; neg=[r for r in en if r["n"].startswith("N")]
S={
"friends/family":r"\b(friend|friends|family|sister|sisters|brother|brothers|wife|husband|girlfriend|boyfriend|daughter|son|sons|mom|mum|dad|parents)\b",
"nome/hug":r"\bnomes?\b|\bgnomes?\b|\bhug(s|ged|ging)?\b",
"theory/lore":r"\btheor\w*|\binterpret\w*|\bmisinterpret\w*|\blore\b|figure out the story|make up your",
"grotesque":r"\bgrotesque\w*|\bdisgust\w*|\bgross(ly|ness)?\b",
"short-but-sweet":r"short (but|and) sweet|sweet (but|and) short|short but",
"chase only":r"\bchas(e|ed|es|ing)\b|run(ning)? (away|from)",
}
for k,p in S.items():
    a=sum(bool(re.search(p,r["text"],re.I)) for r in pos); b=sum(bool(re.search(p,r["text"],re.I)) for r in neg)
    print(f"{k:18s} pos {a:3d} = {100*a/len(pos):4.1f}%   neg {b:3d} = {100*b/len(neg):4.1f}%")
def ctx(S_,p,n=20,w=45):
    for r in S_:
        t=r["text"].replace("\n"," ")
        m=re.search(p,t,re.I)
        if m:
            print("  ",r["n"],t[max(0,m.start()-w):m.end()+w]); n-=1
            if n==0: break
print("NEG 'worth it':"); ctx(neg,r"worth (it|every)",20)
print("NEG intuitive-words:"); ctx(neg,r"intuitive",12,35)
print("NEG nome hits:")
ctx(neg,r"\bnomes?\b|\bgnomes?\b|\bhug(s|ged|ging)?\b",14,70)
print("eat words among NEG nome hits:",sum(1 for r in neg if re.search(r"\bnomes?\b|\bgnomes?\b|\bhug(s|ged|ging)?\b",r["text"],re.I) and re.search(r"\b(eat|eats|eating|ate|eaten|devour\w*|consum\w*|cannibal\w*)\b",r["text"],re.I)))
print("POS escape but no chase word:", sum(1 for r in pos if re.search(r"escap",r["text"],re.I) and not re.search(r"\bchas(e|ed|es|ing)\b|run(ning)? (away|from|for)",r["text"],re.I)))
ctx([r for r in pos if not re.search(r"\bchas(e|ed|es|ing)\b|run(ning)? (away|from|for)",r["text"],re.I)],r"escap",10,60)
