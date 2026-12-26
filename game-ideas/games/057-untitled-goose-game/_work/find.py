import sys,json,re,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8"); f=sys.argv[1]; pat=re.compile(sys.argv[2],re.I); kind=sys.argv[3]; lim=int(sys.argv[4]); w=int(sys.argv[5]) if len(sys.argv)>5 else 160
n=0; tot=0
for line in open(f,encoding='utf-8'):
    d=json.loads(line); t=d.get('text','')
    if kind!='all' and d['kind']!=kind: continue
    m=pat.search(t)
    if m:
        tot+=1
        if n<lim:
            s=max(0,m.start()-w); print(d['n'],d['date'][:7],d['hours_then'],'h help',d['helpful'],'|',t[s:m.end()+w].replace('\n',' ')); n+=1
print('TOTAL',tot)
