import re,sys,json,glob,os
sys.stdout.reconfigure(encoding='utf-8')
b='D:/Omar Games/games/044-madison/'
seen=set("P13 N40 N109 N232 N307 N327 N51 N97 N321 N378 P615 P953 P950 N439 N434 N246 P54 P63 P95 N24 N6 P40 P96 N31 N171 P171 P73 P649 N396 N412 P364 P893 N142 N76 N149 N19 N27 N62 N125 N185 P81 P712 P224 P438 P526 N105 N41 N98 N259 N418 N258 N417 N407 N421 N150 N157 N172 N354 N129 N431 P30 N318 N440 N112 N180 N233 N245 P103 P322 P734 N59 N427 P643 P704 P31 P277 P291 P448 P688 P892 P14 P724 N167 P740 P467 P304 P60 P371 P914 P941 P11 N208 P9 N5 N202 N350 N178 P150 P36 P143 P980 P754 N315 N186 N190 P968 N92 P973 N155 P324 P644 P78 P21".split())
c={}
for f in sorted(glob.glob(b+'*.md'))+[b+'images/index.md']:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for n in re.findall(r'\b[NP]\d{1,3}\b',l):
            c.setdefault(n,[]).append((os.path.basename(f)[:2],i,l))
print(len(c),'cited in all; not yet looked at:',len([n for n in c if n not in seen]))
rows={}
for l in open(b+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in sorted(c,key=lambda x:(x[0],int(x[1:]))):
    if n in seen: continue
    print('=====',n,[(a,i) for a,i,_ in c[n]])
    for a,i,l in c[n][:2]:
        k=l.find(n); print('   MANUAL:',l[max(0,k-190):k+12].replace('\n',' '))
    r=rows.get(n)
    if not r: print('   NO SUCH REVIEW'); continue
    print('   REVIEW',r['language'],r['hours_then'],'h helpful',r['helpful'],':',r['text'][:int(sys.argv[1])].replace('\n',' '))
