import json,re
B='/home/claude/gmwork/games/073-peak/_work/'
R=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
L={'english':'en','schinese':'zh','russian':'ru','brazilian':'pt','spanish':'es','latam':'es','turkish':'tr','japanese':'ja','french':'fr','koreana':'ko'}
tot=0
for k in('negative','positive'):
    out=[];n=1;size=0
    def flush():
        global tot
        open(B+f'tmp/full-{k[:3]}-{n:02d}.txt','w').write('\n'.join(out));print(k,n,len(out),size)
    for x in R:
        if x['kind']!=k: continue
        t=re.sub(r'\s+',' ',x['text'])
        t=re.sub(r'(.)\1{5,}',r'\1\1\1',t)
        t=re.sub(r'(.{2,30}?)\1{4,}',r'\1\1[rep]',t)
        s=f"[{x['n']} {x['date'][2:7]} {x['hours_then']:g}h {L.get(x['language'],x['language'])}{' R' if x['refunded'] else ''}] {t}"
        w=sum(1 if ord(c)<128 else 2.4 if ord(c)>0x2e80 else 1.7 for c in s)
        if size+w>62000: flush(); out=[];size=0;n+=1
        out.append(s);size+=w
    flush()
