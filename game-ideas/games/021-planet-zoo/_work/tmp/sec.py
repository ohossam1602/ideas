import sys,re
sys.stdout.reconfigure(encoding="utf-8")
base=r"D:\Omar Games\games\021-planet-zoo\_work\pages"
n=int(sys.argv[1]); key=sys.argv[2]
for f in sys.argv[3:]:
    t=open(base+"\\"+f,encoding="utf-8").read()
    ms=[m for m in re.finditer(r'(?m)^#+\s*(%s)\b.*$'%key,t)]
    print("=====",f[:40],len(t),[t[m.start():m.end()][:40] for m in ms])
    if ms:
        s=t[ms[0].start():ms[0].start()+n]
        print(re.sub(r'\[\d+\]','',s))
