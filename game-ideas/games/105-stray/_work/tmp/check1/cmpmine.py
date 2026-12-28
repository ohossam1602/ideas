import json,sys
B='/home/claude/run/game-ideas/games/105-stray/_work/tmp/check1/'; H=B+'g/_work/tmp/r2/'
C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
PT={'g':('08-1','+g'),'s':('08-2','+s'),'c':('08-3','+c'),'i':('08-12','+i'),'t':('09-1','st ch'),'p':('09-2','sh pr'),'a':('09-3','ga'),'k':('09-13','sk bt oc')}
g=sys.argv[1]; S=json.load(open(B+'sample.json'))[g]; M={}
for l in open(B+f'mine{g}.txt'):
    p=l.split(); M[g+p[0]]=set(p[1:])
allr=set(S['srs'])|set(x for v in S['top'].values() for x in v)
print('missing',allr-set(M),'extra',set(M)-allr)
for k,(p,c) in PT.items():
    c=set(c.split()); use=S['srs']+S['top'][p]
    w=[n for n in use if C[n]&c]; wo=[n for n in use if not C[n]&c]
    # exactly 25 each, in the drawn order
    w25=w[:25] if len(w)>=25 else w; wo25=wo[:25]
    fp=[n for n in w if k not in M[n] and k+'?' not in M[n]]; fn=[n for n in wo if k in M[n]]
    q=[n for n in use if k+'?' in M[n]]
    print(p,'with',len(w),'I do not see it:',fp,'| without',len(wo),'I see it:',fn,'| doubtful with',[n for n in q if C[n]&c],'without',[n for n in q if not C[n]&c])
