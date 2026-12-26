import re,sys
sys.stdout.reconfigure(encoding='utf-8')
L=open('steamcommunity-com-sharedfiles-filedetails-id-3226227454-a9633.txt',encoding='utf-8').read().split('\n')
heads={104:'base1',267:'base2',388:'base3',430:'horse',501:'pupkit',544:'vet'}
ends=sorted(heads)+[len(L)+1]
for i,h in enumerate(sorted(heads)):
    seg=L[h:ends[i+1]-1]
    # entries are blocks separated by blank lines; title, flavour, description
    blocks=[]; cur=[]
    for l in seg:
        if l.strip()=='':
            if cur: blocks.append(cur); cur=[]
        else: cur.append(l.strip())
    if cur: blocks.append(cur)
    ach=[b for b in blocks if len(b)>=3]
    print(heads[h],len(ach),'blocks of other size:',[b[0][:40] for b in blocks if len(b)<3][:8])
