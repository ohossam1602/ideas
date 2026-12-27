import re,sys,glob
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 60; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
n=0;tot=set()
for f in sorted(glob.glob('full-*.txt')):
    for l in open(f,encoding='utf8'):
        m0=re.match(r'\[([NP]\d+)',l)
        if not m0: continue
        ms=list(pat.finditer(l))
        if not ms: continue
        tot.add(m0.group(1))
        if n<mx:
            last=-999
            for m in ms[:3]:
                if m.start()-last<w: continue
                last=m.end()
                print(m0.group(1),'…'+l[max(0,m.start()-w):m.end()+w].replace('\n',' ')+'…'); n+=1
print('reviews hit:',len(tot))
