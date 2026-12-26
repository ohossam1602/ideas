import re,glob
man=open('02-content.md',encoding='utf-8').read().split('\n')
wiki=open(glob.glob('_work/pages/farmingsimulator-wiki-gg-wiki-harvesters-farming-simulator-25*.txt')[0],encoding='utf-8').read()
i0=[i for i,l in enumerate(man) if l.startswith('### Combine')][0]
i1=[i for i,l in enumerate(man) if l.startswith('### All other machines')][0]
rows={}
for l in wiki.split('\n'):
    if l.startswith('|'):
        c=[x.strip() for x in l.strip('|').split('|')]
        rows.setdefault(re.sub(r'[^a-z0-9]','',c[0].split(' (')[0].lower()),c)
for i in range(i0,i1):
    l=man[i]
    if not l.startswith('|') or l.startswith('| Name') or l.startswith('|--') or l.startswith('|---'): continue
    c=[x.strip() for x in l.strip('|').split('|')]
    key=re.sub(r'[^a-z0-9]','',c[0].lower())
    w=rows.get(key)
    if not w: print(i+1,c[0],'NOT FOUND'); continue
    joined=' | '.join(w).lower().replace(',','')
    miss=[v for v in c[1:4] if v and v.lower().replace(',','') not in joined]
    if miss: print(i+1,c[0],'manual:',c[1:5],'wiki:',w[1:7])
print('done')
