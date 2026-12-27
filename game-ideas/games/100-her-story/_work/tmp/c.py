import json,re,sys,random
r=[json.loads(l) for l in open('/home/claude/gmwork/games/100-her-story/_work/reviews/raw.jsonl')]
r=[x for x in r if x.get('n')]
E=[x for x in r if x['language']=='english']
if sys.argv[1]=='base':
    import collections
    print(len(r), collections.Counter((x['kind']) for x in r)); print(collections.Counter((x['n'][0],x['language']=='english') for x in r)); 
    print(r[0]['kind'], [x for x in r if not re.match(r'^[NP]\d+$',x['n'])][:3])
    sys.exit()
side=sys.argv[1]; p=re.compile(sys.argv[2],re.I); n=int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 70
S=[x for x in E if x['n'][0]==side]
O=[x for x in E if x['n'][0]!=side]
h=[(x,p.search(x['text'])) for x in S]; h=[(x,m) for x,m in h if m]
o=sum(1 for x in O if p.search(x['text']))
print('###',side,len(h),'of',len(S),'| other side',o,'of',len(O),'|',sys.argv[2][:90])
random.seed(7)
if len(h)>n: h=random.sample(h,n)
for x,m in h: print(x['n'],x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
