import re,io,sys,statistics as st
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[]
for l in open('D:/Omar Games/games/001-supermarket-simulator/02-content.md',encoding='utf-8'):
    c=l.split('|')
    if len(c)>=6 and re.match(r'\s*(Start goods|\d+)',c[1]):
        lic=0 if 'Start' in c[1] else int(re.match(r'\s*(\d+)',c[1]).group(1))
        for name,f,box,sh,buy,mk in re.findall(r'([^,()]+(?:, [^,()]+)?) \(([SFZP]); ([\d./ a-z]+?)(?:; )?()([\d.]+) > ([\d.]+)\)',c[4]):
            pass
        for m in re.finditer(r'\(([SFZP]); ([^;)]+); ([\d.]+) > ([\d.]+)\)',c[4]):
            kind,pcs,buy,mk=m.groups()
            p=pcs.strip().split('/')
            shelf=p[-1] if kind!='P' else None
            rows.append((lic,c[2].strip(),c[3].strip(),kind,pcs,float(buy),float(mk),shelf))
print('goods parsed',len(rows), {k:sum(1 for r in rows if r[3]==k) for k in 'SFZP'})
sh=[int(r[7]) for r in rows if r[3]!='P']
print('shelf goods',len(sh),'min',min(sh),'max',max(sh),'median',st.median(sh),'>8:',sum(1 for x in sh if x>8),'<=8:',sum(1 for x in sh if x<=8))
def m(a,b,all=True):
    v=[r[5] for r in rows if a<=r[0]<=b and (all or r[3]!='P')]
    return len(v),round(sum(v)/len(v),2),round(st.median(v),2),min(v),max(v)
for a,b in ((0,9),(20,29),(0,0),(1,9),(10,19),(25,28)):
    print((a,b),'all',m(a,b),'no fruit',m(a,b,False))
for r in rows:
    if r[0] in (25,28) : print(r[0],r[1],r[2],r[3],r[5],r[6])
