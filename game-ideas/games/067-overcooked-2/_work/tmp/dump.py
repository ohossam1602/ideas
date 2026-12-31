import json,re,sys
W='/home/user/gmwork/games/067-overcooked-2/_work/'
rows=[json.loads(l) for l in open(W+'reviews/raw.jsonl')]
L={'schinese':'zh','tchinese':'tw','english':'en','koreana':'ko','brazilian':'br','spanish':'es','latam':'la','russian':'ru','turkish':'tr','french':'fr','german':'de','japanese':'ja','polish':'pl'}
tot={}
for kind in ('negative','positive'):
    out=[];cur='';i=1
    R=[r for r in rows if r['kind']==kind]
    print(kind,len(R),sum(len(r['text']) for r in R), sum(1 for r in R if len(r['text'])>1200), max(len(r['text']) for r in R), 'devans',sum(1 for r in R if r['developer_answer']))
    month=''
    for r in R:
        t=re.sub(r'\s*\n\s*',' / ',r['text'].strip()); t=re.sub(r'[ \t]+',' ',t)
        t=re.sub(r'(.{1,12}?)\1{6,}',lambda m:m.group(1)*3+'[…rep]',t)
        h='%s %sh %s%s%s'%(r['n'],round(r['hours_then']),L.get(r['language'],r['language'][:4]),' H%d'%r['helpful'] if r['helpful']>9 else '',' REF' if r['refunded'] else '')
        m=r['date'][:7]
        e=''
        if m!=month: e='## '+m+'\n'; month=m
        e+='['+h+'] '+t+'\n'
        w=lambda s:sum(2.2 if ord(c)>0x2e80 else (1.4 if ord(c)>0x250 else 1) for c in s)
        if w(cur)+w(e)>29000 and cur:
            open(W+'tmp/full-%s-%02d.txt'%(kind[:3],i),'w').write(cur); i+=1; cur=''
        cur+=e
    open(W+'tmp/full-%s-%02d.txt'%(kind[:3],i),'w').write(cur); print('portions',i)
