import json, re, collections
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
txt=lambda r:(r.get('text') or '')
def nonempty(r): return len(txt(r).split())>=2
neg=[r for r in R if r['kind']=='negative']; pos=[r for r in R if r['kind']=='positive']
print('records',len(R),'neg',len(neg),'pos',len(pos),'nonempty',sum(map(nonempty,neg)),sum(map(nonempty,pos)))
en=[r for r in neg if r['language']=='english']; ep=[r for r in pos if r['language']=='english']
print('english neg',len(en),'english pos',len(ep))
def share(rows,pat):
    p=re.compile(pat,re.I); n=sum(1 for r in rows if p.search(txt(r))); return n, len(rows), round(100*n/max(1,len(rows)),1)
for name,pat in [('control',r'control'),('control or controls word',r'\bcontrols?\b'),('camera',r'camera'),('price etc',r'\b(price|money|worth|refund)'),('youtube',r'you ?tube|youtuber|streamer|pewdie|markiplier|jacksepticeye|let.?s play'),('start/crash',r'crash|black screen|won.?t (start|launch|open)|does(n.?t| not) (start|launch|open|work)|freez'),('music',r'music|soundtrack'),('bug glitch',r'\b(bug|bugs|buggy|glitch|glitches|glitchy)\b')]:
    print(name,'en neg',share(en,pat),'en pos',share(ep,pat))
# by period
def yr(r): return int(r['date'][:4])
a=[r for r in en if yr(r)<=2017]; b=[r for r in en if yr(r)>2017]
print('control en neg 2014-17',share(a,r'control'),'2018+',share(b,r'control'))
c=[r for r in en if yr(r)<=2019]; d=[r for r in en if yr(r)>=2020]
print('start/crash en neg <=2019',share(c,r'crash|black screen|won.?t (start|launch|open)|does(n.?t| not) (start|launch|open|work)|freez'),'>=2020',share(d,r'crash|black screen|won.?t (start|launch|open)|does(n.?t| not) (start|launch|open|work)|freez'))
# hours
def buckets(rows):
    e=[0,0.25,0.5,1,2,5,10,10**9]; out=[0]*7
    for r in rows:
        h=r.get('hours_then')
        if h is None: continue
        for i in range(7):
            if e[i]<=h<e[i+1]: out[i]+=1; break
    return out
NE=[r for r in neg if nonempty(r)]; PO=[r for r in pos if nonempty(r)]
print('neg buckets',buckets(NE),'pos',buckets(PO), 'n',len(NE),len(PO))
import statistics
for nm,rows in [('neg',NE),('pos',PO)]:
    hs=sorted(r['hours_then'] for r in rows if r.get('hours_then') is not None)
    print(nm,'median',statistics.median(hs),'quartile',hs[len(hs)//4],len(hs))
print('refunded neg',sum(1 for r in neg if r.get('refunded')), 'refunded among nonempty', sum(1 for r in NE if r.get('refunded')))
