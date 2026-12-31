import json,re,os
r=[json.loads(l) for l in open('reviews/raw.jsonl')]
def cl(t):
    t=re.sub(r'\s+',' ',t); t=re.sub(r'(.)\1{5,}',r'\1\1\1',t); t=re.sub(r'(.{2,30}?)\1{5,}',r'\1\1[x]',t); return t
for s in 'NP':
    out=[];size=0;i=1
    def fl():
        global out,size,i
        open(f'tmp/{s}{i:02d}.txt','w').write('\n'.join(out)); out=[];size=0;i+=1
    for a in r:
        if a['n'][0]!=s: continue
        l=f"[{a['n']}|{a['date'][:7]}|{a['hours_then']}h|{a['language'][:4]}{'|EA' if a['early_access'] else ''}{'|REF' if a['refunded'] else ''}{'|h'+str(a['helpful']) if a['helpful'] and a['helpful']>9 else ''}] {cl(a['text'])}"
        if a.get('developer_answer'): l+=' ##DEV: '+cl(str(a['developer_answer']))
        n=len(l.encode())
        if size+n>58000: fl()
        out.append(l); size+=n
    fl()
