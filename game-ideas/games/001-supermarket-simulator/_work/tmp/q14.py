exec(open('tmp/chk.py',encoding='utf-8').read())
def part(i,a,b=None):
    r=N[i]; t=r['text'].replace('\n',' ')
    j=t.find(a); print(i,'|',t[max(0,j):j+(b or 500)] if j>=0 else t[:500])
part('N188','6. Bankruptcy',600)
for i,rx in [('N684','30|50|pied|km'),('N1086','pickup|pick-up|vehicle|truck|8 '),('P827','Skateboard'),('N1052','guest|box|click'),('N620','vehicle|one|G ')]:
    t=N[i]['text'].replace('\n',' ')
    hits=list(re.finditer(rx,t,re.I))
    print(i,len(t),' || '.join(t[max(0,m.start()-80):m.end()+80] for m in hits[:4]))
