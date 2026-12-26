import json,sys,io,statistics
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
def med(name,s):
    v=[raw[k]['hours_then'] for k in s.split()]
    print(name,'n',len(v),'median',statistics.median(v),'sorted',sorted(v))
med('restart 09-5','N2 N3 N7 N8 N10 N12 N20 N24 N26 N29 N30 N40 N48 N59 N62 N68 N93 N98')
med('stress 09-11','N2 N9 N11 N20 N29 N35 N50 N55 N56 N74 N80 N83 N91 N102')
neg=[d for d in raw.values() if d['kind']=='negative']
h=sorted(d['hours_then'] for d in neg)
print('neg',len(h),'median',statistics.median(h),'q1',h[len(h)//4],'refunded',sum(bool(d['refunded']) for d in neg))
print('all',len(raw),'pos',sum(d['kind']=='positive' for d in raw.values()))
