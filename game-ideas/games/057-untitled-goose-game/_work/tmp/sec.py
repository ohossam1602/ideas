# prints chosen parts of a saved page: sec.py FILEPART START_REGEX LEN
import sys,io,re,glob,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
base=r"D:\Omar Games\games\057-untitled-goose-game\_work\pages"
args=sys.argv[1:]
for i in range(0,len(args),3):
    part,rx,ln=args[i],args[i+1],int(args[i+2])
    for f in sorted(glob.glob(base+r"\*.txt")):
        if part in os.path.basename(f):
            t=re.sub(r"[ \t]+"," ",open(f,encoding="utf-8",errors="replace").read())
            m=re.search(rx,t)
            print(f"##### {os.path.basename(f)} [{rx}]"); print(re.sub(r"\n+","\n",t[m.start():m.start()+ln]) if m else "NOT FOUND"); print()
            break
