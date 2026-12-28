import re,sys,glob,random
base='/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/tmp/'
src=open(base+'wordcount.py',encoding='utf-8').read()
i=src.index('L={');j=src.index('\n}',i)
ns={};exec(src[i:j+2],ns);L=ns['L']
L['1 maker']=r'one (man|person|guy|dude)|solo dev|single.?hand|一个人|一人|Lucas Pope|卢卡斯|один человек|1인'
L['2 book']=r'book|journal|logbook|日志|手记|журнал'
L['3 detail']=r'detail|细节|細節|детал'
L['4 backwards']=r'revers(e|ed) (order|chrono)|backwards|non.?linear|out of order|倒叙'
L['5 tutorial']=r'tutorial|教程|引导|обучени'
txt=''
for f in sorted(glob.glob(base+'full/*.txt')): txt+=open(f,encoding='utf-8').read()+'\n'
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt)
R=[]
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|([^\]]*)\]',r)
    if m: R.append((m.group(1),r[m.end():].replace('\n',' ')))
w=int(sys.argv[1]);nb=int(sys.argv[2]);ng=int(sys.argv[3])
for key in sys.argv[4:]:
    k=[x for x in L if x.startswith(key+' ')][0]
    c=re.compile(L[k],re.I|re.S)
    for s,n in (('N',nb),('P',ng)):
        h=[(a,t) for a,t in R if a[0]==s and c.search(t)]
        random.seed(95);smp=h if n>=len(h) else random.sample(h,n)
        smp.sort(key=lambda x:int(x[0][1:]))
        print(f'=== {k} {s}: {len(h)} hits, {len(smp)} shown')
        for a,t in smp:
            out=[];last=-1
            for m in c.finditer(t):
                if m.start()<last: continue
                out.append(t[max(0,m.start()-w):m.end()+w]);last=m.end()+w
                if len(out)==2: break
            print(a,'|',' // '.join(out))
