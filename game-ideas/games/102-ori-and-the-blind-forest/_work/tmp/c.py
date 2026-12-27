import re,sys,glob
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]); ids=sys.argv[3:]
d={}
for f in glob.glob('full-*.txt'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\[([NP]\d+)',l)
        if m: d[m[1]]=l
for i in ids:
    l=d.get(i,''); last=-1; n=0
    for m in pat.finditer(l):
        if m.start()<last: continue
        print(i,'…'+l[max(0,m.start()-w):m.end()+w].strip()+'…'); last=m.end()+w; n+=1
        if n>=2: break
    if not n: print(i,'-- none --',l[:160].strip())
