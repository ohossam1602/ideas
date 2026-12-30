import re,sys,collections
for fn in ['tally-pos.md']:
    d=collections.defaultdict(set)
    for l in open(sys.argv[1]+'/'+fn,encoding='utf8'):
        m=re.match(r'^([A-Z]+)[^:]*:\s*([\d,\s]+)',l)
        if m:
            for n in re.findall(r'\d+',m.group(2)):
                d[m.group(1)].add(int(n))
    for k,v in sorted(d.items(),key=lambda x:-len(x[1])): print(k,len(v),end=' | ')
