import re,glob
man=open('02-content.md',encoding='utf-8').read().split('\n')
wiki=glob.glob('_work/pages/farmingsimulator-wiki-gg-wiki-tractors-farming-simulator-25*.txt')[0]
W={}
for l in open(wiki,encoding='utf-8'):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)>=7 and re.match(r'[\d,]+$',c[3]): W[c[0].lower()]=c
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
WN={norm(k):v for k,v in W.items()}
i0=[i for i,l in enumerate(man) if l.startswith('### Small tractors')][0]
i1=[i for i,l in enumerate(man) if l.startswith('### Combine')][0]
n=0;bad=[]
for i in range(i0,i1):
    l=man[i]
    if not l.startswith('|') or l.startswith('| Model') or l.startswith('|--') or l.startswith('|---'): continue
    c=[x.strip() for x in l.strip('|').split('|')]
    if len(c)<4 or not re.match(r'[\d,]+',c[1]): continue
    n+=1
    w=WN.get(norm(c[0]))
    if not w: bad.append((i+1,c[0],'NOT IN WIKI')); continue
    hp=c[2].replace(' ','')
    whp=w[4] if w[4]==w[5] else w[4]+'-'+w[5]
    if c[1]!=w[3] or (hp!=whp and hp!=w[4]+'-'+w[5]) or c[3]!=w[6]:
        bad.append((i+1,c[0],c[1:4],[w[3],whp,w[6]]))
print('manual rows',n,'wiki rows',len(W))
for b in bad: print(b)
