import re,glob,sys
yr={}
for f in glob.glob('full-*.txt'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\[([NP])(\d+) (\d{4})-\d\d ([\d.]+)h (\w+)',l)
        if m: yr[m[1]+m[2]]=(m[3],float(m[4]),m[5])
def load(p):
    d={}
    for l in open(p):
        if l.startswith('#') or ':' not in l: continue
        k,v=l.split(':',1); d.setdefault(k.strip(),set()).update(int(x) for x in re.findall(r'\d+',v))
    return d
for pre,p in (('N','tally.txt'),('P','tallyp.txt')):
    d=load(p); ys=[str(y) for y in range(2015,2027)]
    tot={y:sum(1 for k,v in yr.items() if k[0]==pre and v[0]==y) for y in ys}
    print(pre,'total',[tot[y] for y in ys])
    for k,v in sorted(d.items(),key=lambda x:-len(x[1])):
        c={y:0 for y in ys}; z=0
        for n in v:
            q=yr.get(pre+str(n))
            if q: c[q[0]]+=1; z+=q[2].startswith('zh')
        print(k,len(v),[c[y] for y in ys],'zh',z)
h=sorted(v[1] for k,v in yr.items() if k[0]=='N'); print('N median hours',h[len(h)//2], sum(x<2 for x in h),sum(x>=8 for x in h))
