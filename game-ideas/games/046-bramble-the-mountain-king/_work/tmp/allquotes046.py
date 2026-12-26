import json,sys,re,io,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
base=r"D:\Omar Games\games\046-bramble-the-mountain-king"
def norm(s):
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u00a0',' ').replace('\u2013','-').replace('\u2014','-')
    s=re.sub(r'[*_#>\[\]]','',s)
    s=re.sub(r'\(https?://[^)]*\)','',s)
    s=re.sub(r'\s+',' ',s).lower()
    return s.replace('"',"'")
corp=[]
for f in glob.glob(base+r"\_work\pages\*")+glob.glob(base+r"\_work\steam\*")+glob.glob(base+r"\_work\reviews\*")+[base+r"\_work\notes.md"]:
    try: corp.append((f.split('\\')[-1],norm(open(f,encoding='utf-8',errors='replace').read().replace('\\"','"').replace('\\n',' '))))
    except Exception as e: print('ERR',f,e)
files=sys.argv[1:] or sorted(glob.glob(base+r"\[01]*.md"))
tot=bad=0
for f in files:
    s=open(f,encoding='utf-8').read()
    for line in s.split('\n'):
        for q in re.findall(r'"([^"\n]{6,400})"',line):
            if len(q.split())<3: continue
            tot+=1
            parts=[p.strip(" .,!?;:'") for p in re.split(r'\.\.\.|…',norm(q))]
            parts=[p for p in parts if p]
            hit=[n for n,c in corp if all(p in c for p in parts)]
            real=[h for h in hit if h!='notes.md']
            if not real:
                bad+=1
                print(f.split('\\')[-1],'|',q[:160],'| notes only' if hit else '| NOWHERE','|',line[:90])
print('checked',tot,'bad',bad)
