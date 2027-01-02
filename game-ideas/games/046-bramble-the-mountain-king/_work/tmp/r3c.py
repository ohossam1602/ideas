import json,re
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/'
d=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
t={}
for f in ('tags-neg.txt','tags-pos.txt'):
    for l in open(B+f):
        a=l.split()
        if a and re.match(r'[NP]\d+$',a[0]): t[a[0]]=a[1:]
def lst(kind,p,tag,w=70):
    r=re.compile(p,re.I); hit=[]
    for x in d:
        if x['n'][:1]!=kind: continue
        m=r.search(x['text'] or '')
        if m: hit.append(x['n'])
        T=tag in t.get(x['n'],[])
        if m or T:
            s=max(0,(m.start() if m else 0)-w); e=(m.end() if m else 60)+w
            print('T' if T else '-', x['n'],'|',(x['text'] or '')[s:e].replace('\n',' '))
    print('hits',len(hit),'tagged',sum(1 for k,v in t.items() if k[0]==kind and tag in v))
lst('N',r'\bfps\b|frame ?rate|frames?\b.{0,20}(drop|per)|performance|optimi[sz]|stutter|\blags?\b|laggy|runs (like|bad|poor)|ruckel|bildrate|оптимиз|лага|фпс|фризы|优化|卡顿|掉帧|帧数|최적화|프레임|optimiz|steam ?deck|vram|gpu','PERF')
print('======')
lst('P',r'without (dying|a (single )?death)|no[- ]death|survivor|deathless|not dying|one life|ohne (zu )?(sterben|tod)|без смерт|не умер|无伤|一命|不死|sem morrer|sin morir|sans mourir|ノーデス|노데스|выживш|überlebe','cACH')
