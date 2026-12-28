import difflib,re,json,glob
A='/home/claude/run/game-ideas/games/105-stray/'
rows=[];bad=[]
for f in('08-what-players-liked.md','09-what-players-disliked.md'):
    o=open('g1/'+f).read().split('\n');n=open('g2/'+f).read().split('\n');assert len(o)==len(n)
    real=open(A+f).read()
    for a,b in zip(o,n):
        if a==b: continue
        ta=re.findall(r'\s+|[^\s]+',a);tb=re.findall(r'\s+|[^\s]+',b)
        sm=difflib.SequenceMatcher(None,ta,tb,autojunk=False)
        ops=[x for x in sm.get_opcodes() if x[0]!='equal']
        # group ops closer than 14 tokens
        G=[]
        for t,i1,i2,j1,j2 in ops:
            if G and i1-G[-1][1]<16: G[-1][1]=i2;G[-1][3]=j2
            else: G.append([i1,i2,j1,j2])
        for i1,i2,j1,j2 in G:
            ok=False
            for k in range(0,40):
              for l,r in((k,k),(k+3,k),(k,k+3),(k+8,k),(k,k+8)):
                s=''.join(ta[max(0,i1-l):i2+r]);t=''.join(tb[max(0,j1-l):j2+r])
                if s.strip()==s and len(s)>12 and real.count(s)==1:
                    ok=True;break
              if ok:break
            if ok: rows.append([f,s,t,'counts after the codes above (copy of `count.py`)'])
            else: bad.append((f,''.join(ta[max(0,i1-8):i2+8]),''.join(tb[max(0,j1-8):j2+8])))
json.dump(rows,open('numrows.json','w'),ensure_ascii=False,indent=0)
for r in rows: print(r[0][:2],'|',r[1],' ==> ',r[2])
print('BAD');[print(b) for b in bad]
