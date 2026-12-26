import collections
rows=[l.rstrip('\n').split('\t') for l in open(r'D:\Omar Games\games\052-hello-neighbor\_work\steam\review-history.tsv',encoding='utf-8')]
y=collections.defaultdict(lambda:[0,0]); tot=[0,0]
for r in rows:
    if not r or not r[0][:4].isdigit(): continue
    try: p,n=int(r[1]),int(r[2])
    except Exception as e: print('skip',r); continue
    y[r[0][:4]][0]+=p; y[r[0][:4]][1]+=n; tot[0]+=p; tot[1]+=n
for k,v in sorted(y.items()): print(k,v,round(100*v[0]/(sum(v)),1))
print(tot, round(100*tot[0]/sum(tot),1))
m=[(r[0],int(r[1]),int(r[2])) for r in rows if r and r[0][:4].isdigit()]
m.sort(key=lambda a:-(a[1]+a[2])); print('busiest',m[:12])
for r in m: pass
print([ (a,b,c,round(100*b/(b+c))) for a,b,c in sorted(m) if a[:4] in('2017','2018')])
print([ (a,b,c,round(100*b/(b+c))) for a,b,c in sorted(m) if a[:4] in('2025','2026')])
