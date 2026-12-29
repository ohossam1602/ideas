import re,sys,json,glob
# usage: g.py REGEX width max
txt='\n'.join(open(f).read() for f in sorted(glob.glob('full/*.txt')))
parts=re.split(r'(?m)^(?=\[[NP]\d+ \d{4}-)',txt)
rx=re.compile(sys.argv[1],re.I);w=int(sys.argv[2]) if len(sys.argv)>2 else 120;m=int(sys.argv[3]) if len(sys.argv)>3 else 30
n=0;h=0
for p in parts:
    p=p.replace('\n','')
    g=re.match(r'\[(\S+) (\S+) (\S+) (\S+)\]',p)
    if not g: continue
    ms=list(rx.finditer(p))
    if not ms: continue
    h+=1
    if n<m:
        n+=1
        last=-999
        for x in ms[:3]:
            if x.start()<last+w: continue
            last=x.start()
            print(g.group(1),g.group(2),g.group(4),'|',p[max(0,x.start()-w):x.end()+w])
print('REVIEWS',h)
