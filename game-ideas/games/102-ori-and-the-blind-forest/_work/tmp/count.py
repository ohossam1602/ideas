import re,sys
d={}
for l in open(sys.argv[1]):
    if l.startswith('#') or ':' not in l: continue
    k,v=l.split(':',1); d.setdefault(k.strip(),set()).update(int(x) for x in re.findall(r'\d+',v))
for k,v in sorted(d.items(),key=lambda x:-len(x[1])): print(k,len(v))
