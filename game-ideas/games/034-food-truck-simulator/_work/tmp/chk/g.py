import sys,os,re,json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r.py'),encoding='utf-8').read())
pat=re.compile(sys.argv[1],re.I)
n=int(sys.argv[2]) if len(sys.argv)>2 else 100
w=int(sys.argv[3]) if len(sys.argv)>3 else 110
hits=[]
for r in R:
    m=pat.search(r['text'])
    if m:
        s=r['text'][max(0,m.start()-w):m.end()+w].replace('\n',' ')
        hits.append((r['n'] or '-',r['kind'][:3],r['date'],r['language'][:4],s))
print('hits',len(hits),'neg',sum(1 for h in hits if h[1]=='neg'),'pos',sum(1 for h in hits if h[1]=='pos'))
for h in hits[:n]: print(*h[:4],':',h[4])
