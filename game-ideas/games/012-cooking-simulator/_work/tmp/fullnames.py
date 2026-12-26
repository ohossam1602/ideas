import re,os,glob
names={}
for f in glob.glob('images/*.jpg'):
    b=os.path.basename(f); names[b[:3]]=b
total=0
for md in glob.glob('0*.md')+glob.glob('1*.md'):
    s=open(md,encoding='utf-8').read()
    miss=[m for m in re.findall(r'`(\d{3})`',s) if m not in names]
    if miss: print(md,'UNKNOWN',miss)
    n=[0]
    def rep(m):
        if m.group(1) in names: n[0]+=1; return '`'+names[m.group(1)]+'`'
        return m.group(0)
    s2=re.sub(r'`(\d{3})`',rep,s)
    if n[0]:
        open(md,'w',encoding='utf-8',newline='').write(s2); total+=n[0]; print(md,n[0])
print('replaced',total)
