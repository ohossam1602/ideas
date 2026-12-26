import re,sys,io,math
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
m=open('D:/Omar Games/games/001-supermarket-simulator/02-content.md',encoding='utf-8').read()
rows=[l for l in m.split('\n') if re.match(r'\| (Start goods|\d+)\b',l) and ' > ' in l]
tc=tp=0; res={}; n=0
for r in rows:
    c=r.split('|'); lic=c[1].strip().split(' (')[0]; price=c[3].strip()
    cost=prof=0
    for a in re.finditer(r'\((S|F|Z|P); ([^;()]*); ([\d.]+) > ([\d.]+)\)',r):
        t,box,b,s=a.group(1),a.group(2).strip(),float(a.group(3)),float(a.group(4))
        q=float(box.split()[0]) if t=='P' else float(box.split('/')[0])
        cost+=b*q; prof+=(s-b)*q; n+=1
    tc+=cost; tp+=prof; res[lic]=(price,cost,prof)
for k,v in res.items():
    if True:
        pr=v[0].replace(',','')
        print(k,v[0],'cost %.0f profit %.0f'%(v[1],v[2]), ('rounds %.1f'%(float(pr)/v[2]) if pr.replace('.','').isdigit() else ''))
print('goods',n,'total cost %.0f profit %.0f'%(tc,tp))
