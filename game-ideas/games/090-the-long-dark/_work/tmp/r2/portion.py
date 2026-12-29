import json,re,os,collections
H=os.path.dirname(os.path.abspath(__file__))
R=[json.loads(l) for l in open(H+'/../../reviews/raw.jsonl')]
mi=0
for r in R:
    if not r['n']: r['n']='M1' if r['kind']=='negative' else 'MP1'
json.dump(R,open(H+'/all.json','w'),ensure_ascii=False)
L={'english':'en','schinese':'zh','tchinese':'tw','russian':'ru','german':'de','french':'fr','turkish':'tr','koreana':'ko','brazilian':'br','portuguese':'pt','spanish':'es','latam':'la','ukrainian':'uk','polish':'pl','japanese':'ja','italian':'it','czech':'cs','hungarian':'hu','thai':'th','vietnamese':'vi','dutch':'nl','swedish':'sv','danish':'da','norwegian':'no','finnish':'fi','romanian':'ro','greek':'el','bulgarian':'bg'}
def comp(t):
    t=re.sub(r'\[/?(h\d|b|i|u|list|olist|\*|table|tr|td|th|hr|quote|strike|spoiler|noparse|code)[^\]]*\]',' ',t)
    t=re.sub(r'[⠀-⣿]{4,}',' ',t)
    t=re.sub(r'\s*\n\s*',' / ',t)
    t=re.sub(r'(.)\1{4,}',r'\1\1\1',t)
    t=re.sub(r'((?:\s*/\s*){2,})',' / ',t)
    t=re.sub(r'\s+',' ',t)
    return t.strip()
def tok(s):
    k=0
    for c in s:
        o=ord(c); k+= .27 if o<0x250 else .42 if o<0x600 else 1.0
    return k
import sys
CAP=21000
for g,kind in(('neg','negative'),('pos','positive')):
    buf=[];sz=0;i=1
    def flush():
        global buf,sz,i
        open(f'{H}/read/{g}{i:02d}.txt','w').write('\n'.join(buf)); print(g,i,len(buf),int(sz),buf[0][:8],buf[-1][:8]); buf=[];sz=0;i+=1
    for r in R:
        if r['kind']!=kind: continue
        s=f"{r['n']} {(r['hours_then'] if r['hours_then'] is not None else r['hours_total'])}h {r['date'][2:7]} {L.get(r['language'],r['language'])}{' REF' if r['refunded'] else ''}: {comp(r['text'])}"
        k=tok(s)+8
        if sz+k>CAP: flush()
        # Long lines get split for the Read tool
        for a in range(0,len(s),1800): buf.append(s[a:a+1800])
        sz+=k
    flush()
