import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
sh={'english':'en','schinese':'zh','tchinese':'zht','koreana':'ko','japanese':'ja','russian':'ru','german':'de','french':'fr','spanish':'es','latam':'es','brazilian':'pt','portuguese':'pt','italian':'it','polish':'pl','turkish':'tr'}
def tok(s):
    c=sum(1 for ch in s if ord(ch)>0x2e80); r=sum(1 for ch in s if 0x370<ord(ch)<=0x2e80)
    return c*0.95+r*0.45+(len(s)-c-r)*0.25
tot=0
for p in 'NP':
    parts=[];cur=[];w=0
    for x in rows:
        if not x['n'].startswith(p): continue
        if p=='N' and int(x['n'][1:])<=72: continue
        t=re.sub(r'\s+',' ',x['text']).strip()
        t=re.sub(r'(.)\1{9,}',r'\1\1\1',t)
        t=re.sub(r'\[/?(h\d|b|i|u|list|\*|quote|url|table|tr|td|th|spoiler|strike|hr|olist)[^\]]*\]','',t)
        s=f"[{x['n']}|{x['date'][2:7]}|{x['hours_then']:.0f}h|{sh.get(x['language'],x['language'])}{'|h'+str(x['helpful']) if x['helpful']>20 else ''}{'|REF' if x['refunded'] else ''}] {t}"
        k=tok(s)
        if w+k>15500: parts.append(cur);cur=[];w=0
        cur.append(s);w+=k;tot+=k
    parts.append(cur)
    for i,c in enumerate(parts,1):
        out=[]
        for s in c:
            while len(s)>1400:
                j=s.rfind(' ',0,1400)
                if j<900:j=1400
                out.append(s[:j]);s=s[j:]
            out.append(s)
        open(f'tmp/full/{p}{i+1:02d}.txt','w',encoding='utf-8').write('\n'.join(out))
    print(p,len(parts))
print(int(tot))
