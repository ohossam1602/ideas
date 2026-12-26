import re,collections
t=open('02-content.md',encoding='utf8').read()
sec=t.split('## 10. The 30 days')[1].split('## 11.')[0]
c=collections.Counter();per={}
for line in sec.splitlines():
    m=re.match(r'\| (\d+) \| [^|]+ \| ([^|]+) \|',line)
    if m:
        cars=[x.strip() for x in m.group(2).split(',') if x.strip() and x.strip()!='none']
        k=collections.Counter()
        for x in cars:
            a=re.match(r'(ok|x|S|R|B)',x).group(1);k[a]+=1;c[a]+=1
        per[int(m.group(1))]=k
tot=sum(c.values());print(tot,c,{k:round(v*100/tot,1) for k,v in c.items()})
ch=[(1,5),(6,9),(10,12),(13,16),(17,19),(20,23),(24,26),(27,30)]
for a,b in ch:
    s=collections.Counter()
    for d in range(a,b+1): s+=per[d]
    n=sum(s.values());print(a,b,n,dict(s),'ok share',round(100*s['ok']/n))
s=collections.Counter()
for d in range(1,17): s+=per[d]
print('ch1-4 ok',round(100*s['ok']/sum(s.values())))
s=collections.Counter()
for d in range(17,31): s+=per[d]
print('ch5-8 ok',round(100*s['ok']/sum(s.values())))
ach=t.split('## 15. Achievements')[1].split('## 16.')[0]
n=0
for line in ach.splitlines():
    m=re.match(r'\| ([^|]+) \| ([^|]+) \| ([^|]+) \|',line)
    if m and m.group(1) not in('Name','---'):
        k=len(m.group(3).replace('/',',').split(','));n+=k
print('achievements',n)
