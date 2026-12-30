import json,re,sys,glob
base='/home/user/gmwork/games/078-wobbly-life/_work/'
raw={}
for l in open(base+'reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); raw[d.get('n')]=d
key=[k for k in ('text','review','t') if k in d][0]
for kind in ('negative','positive'):
    out=[]
    for f in sorted(glob.glob(base+'reviews/%s-*.txt'%kind)):
        t=open(f,encoding='utf8').read()
        for m in re.finditer(r'^\[([NP]\d+) \|[^\]]*\] ?(.*?)(?=^\[[NP]\d+ \||\Z)',t,re.S|re.M):
            n,body=m.group(1),m.group(2)
            c=re.search(r'\[\+(\d+) characters\]\s*$',body)
            if c:
                full=re.sub(r'\s+',' ',raw[n][key]); full=full.strip()
                k=int(c.group(1))
                out.append('[%s] …%s'%(n,full[max(0,len(full)-k-40):]))
    open(base+'tmp/tails-%s.txt'%kind,'w',encoding='utf8').write('\n'.join(out))
    print(kind,len(out),sum(map(len,out)))
