import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/094-this-war-of-mine/_work/reviews/raw.jsonl')]
L={'english':'en','german':'de','schinese':'zh','tchinese':'tw','russian':'ru','french':'fr','brazilian':'br','turkish':'tr','japanese':'ja','koreana':'ko','spanish':'es','latam':'la','polish':'pl','italian':'it'}
def tok(s):
    t=0
    for c in s:
        o=ord(c)
        t+= .26 if o<128 else (.45 if o<0x530 else (1.0 if o>0x2e00 else .8))
    return t
seen={}
def clean(s):
    s=re.sub(r'\s+',' ',s)
    s=re.sub(r'([^\w\s])\1{3,}',r'\1\1',s)
    s=re.sub(r'[\u2500-\u259f\u2800-\u28ff]{3,}','#',s)
    s=re.sub(r'(# ?){3,}','# ',s)
    s=re.sub(r'\[/?(h1|h2|h3|b|i|u|list|\*|olist|hr|table|tr|td|strike|quote)\]','',s)
    return s.strip()
for k in('negative','positive'):
    out=[];n=1;t=0
    def flush():
        global out,n,t
        if out: open(f'/home/claude/gmwork/games/094-this-war-of-mine/_work/tmp/read/{k[:3]}-{n:02d}.txt','w').write('\n'.join(out)+'\n'); print(k,n,round(t),out[0][:8],out[-1][:8]); n+=1
        out=[];t=0
    for x in R:
        if x['kind']!=k or not x['n'][1:]: continue
        if k=='negative' and int(x['n'][1:])<88: seen.setdefault(clean(x['text']),x['n']); continue
        s=clean(x['text'])
        if s in seen: s='(same text as '+seen[s]+')'
        else: seen[s]=x['n']
        line=f"{x['n']} {x['date'][2:7]} {round(x['hours_then'] or 0)}h {L.get(x['language'],x['language'])} {'REF ' if x['refunded'] else ''}| {s}"
        q=tok(line)
        if t+q>17800: flush()
        out.append(line);t+=q
    flush()
