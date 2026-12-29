# brings inside.json and the sentences up to date: finds each figure by its old words (numbers free), writes the counted value, stores the words before it anew
import json,re,sys,os
sys.path.insert(0,os.getcwd()); import figures as F
G='../../../'; E=json.load(open('../repair2/inside.json')); T={f:open(G+f).read() for f in {e[0] for e in E}}
def rx(s): return re.sub(r'\\?\d+(?:\\?[.,]\d+)?',lambda m:r'\d+(?:[.,]\d+)?',re.escape(s))
S={}
bad=0
for i,(f,key,pre,v) in enumerate(E):
    vr=r'[^.]*?\d+ \(\d+ %\)(?=\.\s)' if key=='refl' else rx(v)
    ms=list(re.finditer('('+rx(pre)+')('+vr+')',T[f]))
    if len(ms)!=1: bad+=1; print('LOCATE',len(ms),f,key,repr(pre),v); continue
    now=F.tok(re.match(r'\{(.*)\}','{'+key+'}')); S.setdefault(f,[]).append((ms[0].start(2),ms[0].end(2),now,i,ms[0][2]))
if bad and '-f' not in sys.argv: sys.exit()
N=list(E)
for f,L in S.items():
    L.sort(); t=T[f]; out='';p=0; pos={}
    for a,b,now,i,old in L:
        assert a>=p,(f,i); out+=t[p:a]; pos[i]=len(out); out+=now; p=b
        if now!=old: print(f,E[i][1],old,'->',now)
    out+=t[p:]
    for i,q in pos.items(): N[i]=[f,E[i][1],out[max(0,q-45):q],F.tok(re.match(r'\{(.*)\}','{'+E[i][1]+'}'))]
    # main table and grids
    k='T8' if f.startswith('08') else 'T9'
    for row in F.tok(re.match(r'\{(.*)\}','{'+k+'}')).split('\n'):
        n=row.split('|')[1].strip(); m=re.search(rf'\n\| {n} \| [^\n]*',out); new='\n'+row
        if m[0]!=new:
            print(m[0].strip(),'->',row); out=out.replace(m[0],new,1)
    for g in (('G8h','G8e','G8l') if k=='T8' else ('G9h','G9e','G9y','G9l')):
        q=F.tok(re.match(r'\{(.*)\}','{'+g+'}')); 
        for h0 in [q.split('\n')[0]]:
            a=out.find(h0)
            if a<0: print('GRID HEAD NOT FOUND',g,h0); continue
            old=out[a:a+out[a:].index('\n\n')]
            if old!=q:
                for x,y in zip(old.split('\n'),q.split('\n')):
                    if x!=y: print(' ',x,'->',y)
                out=out.replace(old,q,1)
    if '-w' in sys.argv: open(G+f,'w').write(out)
    # words before each figure, read again from the finished text
    for i in pos:
        pr=N[i][2]; assert pr+N[i][3] in out,(i,N[i])
if '-w' in sys.argv: json.dump(N,open('inside.json','w'),ensure_ascii=False)
