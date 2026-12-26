# find in pages: fp.py FILEPART REGEX [before after] ; FILEPART "." = all pages
import sys,io,re,glob,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
part,rx=sys.argv[1],sys.argv[2]
b=int(sys.argv[3]) if len(sys.argv)>3 else 150
a=int(sys.argv[4]) if len(sys.argv)>4 else 200
mx=int(sys.argv[5]) if len(sys.argv)>5 else 6
base=r"D:\Omar Games\games\057-untitled-goose-game\_work"
files=sorted(glob.glob(base+r"\pages\*.txt")+glob.glob(base+r"\pdf\*.txt")+glob.glob(base+r"\steam\*.md"))
for f in files:
    n=os.path.basename(f)
    if part!="." and part not in n: continue
    t=re.sub(r"\s+"," ",open(f,encoding="utf-8",errors="replace").read())
    k=0
    for m in re.finditer(rx,t,re.I):
        print(f"[{n[:60]}] ...{t[max(0,m.start()-b):m.end()+a]}...\n"); k+=1
        if k>=mx: break
