# list every quoted passage of the text files and tell where (or whether) it is found in the collected material
import re,json,glob,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8")
B="D:/Omar Games/games/007-fast-food-simulator/"
def norm(s):
    s=s.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"').replace("\u2026","...").replace("\xa0"," ")
    return re.sub(r"\s+"," ",s).lower()
revs=[]
for l in open(B+"_work/reviews/raw.jsonl",encoding="utf-8"):
    try: d=json.loads(l)
    except: continue
    revs.append(norm(json.dumps(d,ensure_ascii=False).replace('\\n',' ').replace('\\"','"').replace('\\r',' ').replace('\\t',' ')))
R="\n".join(revs)
P=""
for f in glob.glob(B+"_work/pages/*")+glob.glob(B+"_work/steam/*"):
    P+=norm(open(f,encoding="utf-8",errors="ignore").read())+"\n"
N=norm(open(B+"_work/notes.md",encoding="utf-8").read())
I=norm(open(B+"images/index.md",encoding="utf-8").read())
fs=sys.argv[1:] or sorted(glob.glob(B+"[01]*.md"))
for f in fs:
    if not f.startswith("D:"): f=B+f
    t=open(f,encoding="utf-8").read()
    print("##",f.split("/")[-1])
    for m in re.finditer(r'"([^"\n]{3,400})"',t):
        q=norm(m.group(1)).strip(" .,;:!?")
        w=[]
        if q in R: w.append("review")
        if q in P: w.append("page")
        if q in N: w.append("notes")
        if q in I: w.append("index")
        if not ("review" in w or "page" in w):
            line=t[:m.start()].count("\n")+1
            print(f"  l.{line} {w} : {m.group(1)[:160]}")
