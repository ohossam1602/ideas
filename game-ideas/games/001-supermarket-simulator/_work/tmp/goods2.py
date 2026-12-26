import re,sys,io,glob
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/'
g=open(glob.glob(R+'_work/pages/steamcommunity-com-sharedfiles-filedetails-id-3671962454*')[0],encoding='utf-8').read().split('\n')
g=[x.strip() for x in g if x.strip()]
def f(s): return float(s[1:].replace(',',''))
items=[]
for i,x in enumerate(g):
    if x in ('Shelf','Fridge','Freezer','Frisge','Produce Stall') and i+7<len(g):
        m=[v for v in g[i+1:i+9] if v.startswith('$')]
        if len(m)>=4:
            on,pu=f(m[0]),f(m[2]); cost=2*(pu-on)
            items.append((g[i-1],x,cost,cost+on))
m=open(R+'02-content.md',encoding='utf-8').read()
tp=[(a.group(1).strip(),a.group(2),float(a.group(3)),float(a.group(4))) for a in re.finditer(r'([^|()]+?) \((S|F|Z|P);[^;()]*; ([\d.]+) > ([\d.]+)\)',m)]
print('guide',len(items),'table',len(tp))
left=list(items); bad=[]
for name,t,c1,m1 in tp:
    j=next((k for k,a in enumerate(left) if abs(a[2]-c1)<=0.03 and abs(a[3]-m1)<=0.03),None)
    if j is None: bad.append((name,c1,m1))
    else: left.pop(j)
print('unmatched table goods',len(bad),bad)
print('guide unused',len(left),[(a[0],round(a[2],2),round(a[3],2)) for a in left][:12])
