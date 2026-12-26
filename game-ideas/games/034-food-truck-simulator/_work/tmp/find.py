# usage: find.py REGEX [context chars] [max hits] : searches reviews (raw.jsonl), pages, steam texts
import sys,json,re,io,os,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rx=re.compile(sys.argv[1],re.I); ctx=int(sys.argv[2]) if len(sys.argv)>2 else 120; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
base='D:/Omar Games/games/034-food-truck-simulator/_work/'
where=sys.argv[4] if len(sys.argv)>4 else 'all'
n=0
if where in('all','rev'):
    for l in open(base+'reviews/raw.jsonl',encoding='utf-8'):
        r=json.loads(l)
        t=(r.get('text') or '').replace('\n',' ')
        for m in rx.finditer(t):
            n+=1
            if n<=mx: print(r['n'],r['date'],r['language'],r['helpful'],'|',t[max(0,m.start()-ctx):m.end()+ctx])
if where in('all','pages'):
    for f in sorted(glob.glob(base+'pages/*.txt'))+sorted(glob.glob(base+'steam/*.md')):
        t=open(f,encoding='utf-8',errors='replace').read().replace('\n',' ')
        for m in rx.finditer(t):
            n+=1
            if n<=mx: print(os.path.basename(f)[:50],'|',t[max(0,m.start()-ctx):m.end()+ctx])
print('hits',n)
