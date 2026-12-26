import glob,io,re
for f in sorted(glob.glob("*.txt")):
    t=io.open(f,encoding="utf-8",errors="replace").read()
    a=re.search(r"^ADDRESS: (.*)$",t,re.M)
    h=re.search(r"^# (.*)$",t,re.M)
    print(len(t),"|",(a.group(1) if a else f)[:100],"|",(h.group(1) if h else "")[:90])
