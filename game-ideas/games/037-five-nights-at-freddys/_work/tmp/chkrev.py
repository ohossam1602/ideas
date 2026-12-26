import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(line); R[d['n']]=d
def show(n,pat,w=90):
    d=R[n]; t=d['text'].replace('\n',' ')
    m=re.search(pat,t,re.I)
    if m:
        a=max(0,m.start()-w); print(n,d['language'][:3],'|',t[a:m.end()+w])
    else:
        print(n,d['language'][:3],'| NOMATCH:',t[:220])
for n,p in [a.split(':',1) for a in open(sys.argv[1],encoding='utf-8').read().split('\n') if ':' in a]:
    show(n,p)
