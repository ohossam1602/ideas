import re,json,glob,sys
seen=set(open('/home/claude/gmwork/games/094-this-war-of-mine/_work/tmp/seen.txt').read().split())
R={}
for l in open('/home/claude/gmwork/games/094-this-war-of-mine/_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); R[('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(r['n']))]=re.sub(r'\s+',' ',r['text'])
U={}
for f in sorted(glob.glob('/home/claude/gmwork/games/094-this-war-of-mine/[01]*.md')):
    for l in open(f,encoding='utf8'):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',l):
            U.setdefault(m[1],[]).append((f[-30:-3].split('/')[-1][:2],l[max(0,m.start()-170):m.end()+5].strip()))
todo=[k for k in U if k not in seen]
print(len(U),len(todo))
if len(sys.argv)>1:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for k in sorted(todo,key=lambda k:(k[0],int(k[1:])))[a:b]:
        print('==',k,' || '.join(x[0]+': '+x[1] for x in U[k])); print('   >>',R.get(k,'NONE')[:int(sys.argv[3])])
