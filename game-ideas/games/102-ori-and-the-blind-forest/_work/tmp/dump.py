import json,sys,re
src,out=sys.argv[1:3]
L=[json.loads(l) for l in open(src,encoding='utf8')]
code={'schinese':'zh','tchinese':'zht','english':'en','russian':'ru','german':'de','french':'fr','japanese':'ja','koreana':'ko','brazilian':'br','spanish':'es','turkish':'tr'}
def clean(t):
    t=re.sub(r'\[/?(b|i|u|h1|h2|h3|list|olist|\*|quote|spoiler|table|tr|td|th|strike|hr|url[^\]]*)\]',' ',t)
    lines=[l.strip() for l in t.split('\n')]
    o=[]
    for l in lines:
        if not l: continue
        if re.match(r'^[-\s]*(☐|⬜|□|🔲|◻|\[ \]|❏|▢)',l) : continue
        o.append(l)
    t=' / '.join(o)
    t=re.sub(r'(.)\1{4,}',r'\1\1\1',t)
    t=re.sub(r'\s+',' ',t)
    return t
def est(t):
    c=sum(1 for x in t if ord(x)>0x2e80); r=sum(1 for x in t if 0x400<=ord(x)<0x530); 
    return c*1.15+r*0.45+(len(t)-c-r)*0.27
parts={}
for k in ('negative','positive'):
    cur=[];s=0;i=1
    tot=0
    for r in L:
        if r['kind']!=k: continue
        h=f"[{r['n']} {r['date'][:7]} {r['hours_then']}h {code.get(r['language'],r['language'][:4])}{' h'+str(r['helpful']) if r['helpful']>9 else ''}{' REFUND' if r['refunded'] else ''}] "
        t=h+clean(r['text'])+(' >>DEV: '+clean(str(r['developer_answer'])) if r.get('developer_answer') else '')
        e=est(t);tot+=e
        if s+e>21500 and cur:
            open(f'{out}/full-{k[0]}{i:02d}.txt','w').write('\n'.join(cur));cur=[];s=0;i+=1
        cur.append(t);s+=e
    open(f'{out}/full-{k[0]}{i:02d}.txt','w').write('\n'.join(cur))
    print(k,i,tot)
