import re,glob
B='/home/user/gmwork/games/095-return-of-the-obra-dinn/'
n=open(B+'_work/notes.md',encoding='utf-8').read()
ids=set()
for m in re.finditer(r'\b([NP])(\d+)(?:\.\.\s*|/|, ?|\+| and | )([NP]?)(\d+)\b',n):
    a,b=int(m[2]),int(m[4])
    if 0<b-a<=2: ids|={m[1]+m[2],m[1]+m[4]}
print(len(ids))
man={}
for f in sorted(glob.glob(B+'[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b[NP]\d+\b',l):
            if m[0] in ids: man.setdefault(m[0],[]).append((f.split('/')[-1][:2],i,l[max(0,m.start()-110):m.start()+4].replace('\n',' ')))
for k in sorted(man,key=lambda x:(x[0],int(x[1:]))):
    print(k)
    for a in man[k]: print('    ',a[0],a[1],a[2])
