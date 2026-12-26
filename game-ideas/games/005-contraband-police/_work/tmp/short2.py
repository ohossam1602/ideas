import re,glob,io,json,unicodedata
def norm(s):
    s=unicodedata.normalize("NFKC",s).lower()
    s=s.replace("’","'").replace("‘","'").replace("“",'"').replace("”",'"')
    return re.sub(r"\s+"," ",s)
corpus=[]
for f in glob.glob("_work/pages/*.txt")+glob.glob("_work/steam/*")+["_work/notes.md"]:
    try: corpus.append(norm(io.open(f,encoding="utf-8",errors="replace").read()))
    except Exception: pass
for l in io.open("_work/reviews/raw.jsonl",encoding="utf-8"):
    x=json.loads(l); corpus.append(norm(x["text"]+" "+x.get("developer_answer","") if isinstance(x.get("developer_answer",""),str) else x["text"]))
big="\n".join(corpus)
miss={}
for f in sorted(glob.glob("[01]*.md"))+["images/index.md"]:
    s=io.open(f,encoding="utf-8").read()
    for line_no,line in enumerate(s.split("\n"),1):
        parts=re.split(r'["“”]',line)
        if len(parts)%2==0: print("UNBALANCED",f,line_no)
        for q in parts[1::2]:
            q=q.strip()
            n=len(q.split())
            if n<1 or n>3: continue
            key=norm(q).strip(" .,!?:;")
            if not key or re.fullmatch(r"[\W\d_]+",key): continue
            if key not in big:
                miss.setdefault((f,q),[]).append(line_no)
print(len(miss),"short quotes not found")
for (f,q),ln in miss.items(): print(f,ln,repr(q))
