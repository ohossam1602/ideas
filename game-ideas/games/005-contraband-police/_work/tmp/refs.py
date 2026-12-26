import json,re,sys
r={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    x=json.loads(l); r[x['n']]=x
for t in sys.argv[1].split(','):
    x=r.get(t)
    if not x: print(t,'MISSING'); continue
    s=x['text'].replace('\n',' ')
    pat=sys.argv[2] if len(sys.argv)>2 else r'(\d{1,3}\s?(hours|hrs|h\b)|maxed|max out|calm|Quarantine|starts simple|cars|after two|two days)'
    m=re.search(r'.{0,70}(?:'+pat+r').{0,70}',s,re.I)
    print(t,x.get('hours_then'),x['language'],'|',(m.group(0) if m else s[:150])[:190])
