import re,glob,os,sys
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image
imgs=sorted(os.path.basename(p) for p in glob.glob("images/*.jpg"))
txt={f:open(f,encoding="utf-8").read() for f in sorted(glob.glob("[01]*.md"))}
idx=open("images/index.md",encoding="utf-8").read()
for i in imgs:
    where=[f[:2] for f,t in txt.items() if i in t]
    print(i, Image.open("images/"+i).size, "used in:",",".join(where) or "-", "" if i in idx else "NOT IN INDEX")
names=set(re.findall(r"`(\d{3}-[a-z0-9-]+\.jpg)`"," ".join(txt.values())))
print("named but missing:", [n for n in names if n not in imgs])
for f,t in txt.items():
    for m in re.finditer(r"`(\d{3}-[^`]*)`[^`]{0,12}(?:to|bis|and)[^`]{0,4}`(\d{3}-[^`]*)`",t): print("range",f,m.group(0))
