import re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
L=open('steamcommunity-com-sharedfiles-filedetails-id-3226227454-a9633.txt',encoding='utf-8').read().split('\n')
heads={104:'base1',267:'base2',388:'base3',430:'horse',501:'pupkit',544:'vet'}
ends=sorted(heads)+[len(L)+1]
w=open(glob.glob('wemod-com-cheats-animal-shelter-trainers-achievements-*.txt')[0],encoding='utf-8').read()
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
wn=norm(w)
for i,h in enumerate(sorted(heads)):
    seg=L[h:ends[i+1]-1]
    blocks=[];cur=[]
    for l in seg:
        if l.strip()=='':
            if cur: blocks.append(cur);cur=[]
        else: cur.append(l.strip())
    if cur: blocks.append(cur)
    ach=[b for b in blocks if len(b)>=3 and not b[0].startswith(('31 Comments','< >','Kitsune','Crane','This game','Something'))]
    inw=[b for b in ach if norm(b[0]) in wn]
    print(heads[h],len(ach),'in wemod:',len(inw))
    if heads[h] in('horse','pupkit','vet'):
        print('   ',[(b[0],'W' if norm(b[0]) in wn else '-') for b in ach])
