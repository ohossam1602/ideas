# usage: show.py outfile maxchars N1 N2 ... : prints reviews with codes
import json,sys,re,os
H=os.path.dirname(os.path.abspath(__file__))
exec(open(H+'/portion.py').read().split('def tok')[0].split("json.dump")[0].split('H=os')[0])
src=open(H+'/portion.py').read()
exec(src[src.index('def comp'):src.index('def tok')])
exec([l for l in src.split('\n') if l.startswith('L={')][0])
R={r['n']:r for r in json.load(open(H+'/all.json'))}
C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    if os.path.exists(H+'/'+f):
        for l in open(H+'/'+f):
            n,c=l.rstrip('\n').split('\t'); C[n]=c
def line(n,m=10**9):
    r=R[n]; h=r['hours_then'] if r['hours_then'] is not None else r['hours_total']
    return f"[{C.get(n,'')}] {n} {h}h {r['date'][2:7]} {L.get(r['language'],r['language'])}{' REF' if r['refunded'] else ''}: {comp(r['text'])[:m]}"
if __name__=='__main__':
    m=int(sys.argv[2]); ls=[]
    for n in sys.argv[3:]:
        s=line(n,m)
        ls+=[s[a:a+1800] for a in range(0,len(s),1800)]
    t='\n'.join(ls)
    if sys.argv[1]=='-': print(t)
    else: open(sys.argv[1],'w').write(t)
