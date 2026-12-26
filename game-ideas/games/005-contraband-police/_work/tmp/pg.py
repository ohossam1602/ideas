import re,sys,glob,io
pat=re.compile(sys.argv[2],re.I)
for f in glob.glob("pages/"+sys.argv[1]):
    t=io.open(f,encoding="utf-8",errors="replace").read()
    n=0
    for m in pat.finditer(t):
        s=t[max(0,m.start()-220):m.end()+220].replace("\n"," ")
        print(f.split(chr(92))[-1][:40],"|",s); n+=1
        if n>=int(sys.argv[3]): break
