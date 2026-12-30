import collections,json,sys,re
base='/home/user/gmwork/games/084-subnautica/_work/'
lang={};date={}
import glob
for f in sorted(glob.glob(base+'reviews/%s-0*.txt'%('negative' if len(sys.argv)<2 else sys.argv[1]))):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\[([NP]\d+) \| (\d{4}-\d\d) \| ([\d.]+) h \| (\w+)(.*?)\]',l)
        if m: lang[m[1]]=m[4]; date[m[1]]=(m[2],'early access' in m[5],float(m[3]))
t=collections.defaultdict(set)
for l in open(base+'tmp/'+('themes.txt' if len(sys.argv)<2 else 'themes-pos.txt')):
    if l.startswith('#') or not l.strip(): continue
    p=l.split(); t[p[0]]|=set(p[1:])
n=len(lang); print('reviews',n)
ea=[k for k in lang if date[k][0]<'2018-01']; print('before 2018-01',len(ea))
for k,v in sorted(t.items(),key=lambda x:-len(x[1])):
    bad=[x for x in v if x not in lang]
    print(k,len(v),'| before 2018:',sum(1 for x in v if x in lang and date[x][0]<'2018-01'),'| 2018-02:',sum(1 for x in v if x in lang and date[x][0]=='2018-02'),'| later',sum(1 for x in v if x in lang and date[x][0]>='2018-03' or x in lang and date[x][0]=='2018-01'), bad or '')
