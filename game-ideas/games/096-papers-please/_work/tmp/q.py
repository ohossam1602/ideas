import re,sys
L=[l for l in open("tmp/all.txt",encoding="utf-8")]
n=int(sys.argv[2]) if len(sys.argv)>2 else 12; w=int(sys.argv[3]) if len(sys.argv)>3 else 130
rx=re.compile(sys.argv[1],re.I); hits=[l for l in L if rx.search(l.split("] ",1)[-1])]
print("==",sys.argv[1],"reviews:",len(hits),"N:",sum(h.startswith("[N") for h in hits),"P:",sum(h.startswith("[P") for h in hits))
for h in hits[:n]:
    m=rx.search(h,h.index("] ")); s=max(0,m.start()-w)
    print(h[:h.index(" ")]+"]", h[s:m.end()+w].strip().replace("\n"," "))
