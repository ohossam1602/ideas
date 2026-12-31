import re,sys,glob
sys.path.insert(0,'_work/tmp')
from cnt import R
seen=set('P126 P20 P153 P507 P605 P515 P464 P178 P490 P460 P251 P252 P316 P441 N518 N453 P577 P712 P254 P501 P750 N210 N413 P483 P544 P527 P209 P141 P158 N404 P39 P11 P101 P112 P637 P405 P996 P920 P434 P1014 P923 P1052 N158 N187 P235 P305 N34 N19 N147 N243 N219 N72 P188 P149 P821 P576 P340 N473 N65 N439 P327 P528 N35 N524 N479 N890 N796 P691 P614 P783 P596 P479 N220 N557 P4 P147 N542 N389 P292 N313 N263 N448 N876 N731 P281 N186 P837 P594 N723 P366 N258 P913 N427 N660 P749 N684 P831 P845 P530 P980 N637 N441 N478 N923 P163 P609 P951 P380 P522 P383 P242 P95 P1035 N646 N742 N971 P142 N236 P608 N984 N42 N56 N613'.split())
use={}
for f in sorted(glob.glob('0*.md')+glob.glob('1[01]*.md')):
    for l in open(f):
        for c in set(re.findall(r'\b([NP]\d+)\b',l)): use.setdefault(c,[]).append(f[:2]+': '+l.strip())
ks=[k for k in use if k not in seen and k in R]
bad=[k for k in use if k not in R]
print('distinct',len(use),'to read',len(ks),'unknown',bad)
a,b=int(sys.argv[1]),int(sys.argv[2])
for k in sorted(ks,key=lambda k:(k[0],int(k[1:])))[a:b]:
    print('\n##',k,R[k]['date'][:7],re.sub(r'\s+',' ',R[k]['text'])[:1100])
    for l in use[k]:
        i=l.find(k); print('   >',l if len(l)<230 else l[:4]+'...'+l[max(4,i-170):i+30])
