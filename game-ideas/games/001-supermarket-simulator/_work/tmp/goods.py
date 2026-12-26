import re,sys,io,glob,collections as c
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/'
g=open(glob.glob(R+'_work/pages/steamcommunity-com-sharedfiles-filedetails-id-3671962454*')[0],encoding='utf-8').read().split('\n')
g=[x.strip() for x in g if x.strip()]
items=[]
for i,x in enumerate(g):
    if x in ('Shelf','Fridge','Freezer','Stall','Produce Stand','Produce') and i+6<len(g):
        money=[v for v in g[i+1:i+9] if v.startswith('$')]
        if len(money)>=3: items.append((g[i-1],x,g[i+1],g[i+2],money[0],money[2]))
print('guide items',len(items))
for a in items[:4]: print(a)
j=[i for i,x in enumerate(g) if x.startswith('$2.99')][:2]
for i in j: print(g[i-8:i+10])

gp=c.Counter((float(a[4][1:].replace(',','')),float(a[5][1:].replace(',',''))) for a in items)
m=open(R+'02-content.md',encoding='utf-8').read()
tp=[]
for mm in re.finditer(r'([^|,()]+?) \((S|F|Fz|P);[^;()]*; ([\d.]+) > ([\d.]+)\)',m):
    tp.append((mm.group(1).strip(),float(mm.group(3)),float(mm.group(4))))
print('table goods',len(tp))
tc=c.Counter((a[1],a[2]) for a in tp)
miss=[t for t in tp if (t[1],t[2]) not in gp]
print('table pairs not in guide:',len(miss),miss[:12])

def f(s): return float(s[1:].replace(',',''))
def val(a):
    money=None
items2=[]
for i,x in enumerate(g):
    if x in ('Shelf','Fridge','Freezer','Stall','Produce Stand','Produce') and i+6<len(g):
        m=[v for v in g[i+1:i+9] if v.startswith('$')]
        if len(m)>=4:
            on,onbox,pu,pubox=[f(v) for v in m[:4]]
            cost=2*(pu-on); items2.append((g[i-1],x,g[i+1],round(cost,2),round(cost+on,2),on,onbox))
left=list(items2); bad=[]
for name,c1,m1 in tp:
    j=next((k for k,a in enumerate(left) if abs(a[3]-c1)<=0.03 and abs(a[4]-m1)<=0.03),None)
    if j is None: bad.append((name,c1,m1))
    else: left.pop(j)
print('unmatched table goods',len(bad)); print(bad[:30])
print('guide items not used',len(left)); print([(a[0],a[1],a[3],a[4]) for a in left][:30])
