import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
src=open('_work/tmp/chk1.py',encoding='utf-8').read()
main=re.search(r"^bk=r'(.*)'\s*$",src,re.M).group(1)
extra=r'blues knee|b+l+u+e* ?k+n+e+[es]*(?![a-z])|блю ?ни+с+|blu ?niz'
rx=re.compile('(?:'+main+')|'+extra,re.I)
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
for lab,S in (('positive',[r for r in R if r.get('n','').startswith('P')]),('negative',[r for r in R if r.get('n','').startswith('N')])):
    a=[r['n'] for r in S if re.search(main,r['text'],re.I)]; b=[r['n'] for r in S if rx.search(r['text'])]
    print(lab,len(S),'main',len(a),'with extra spellings',len(b),'added',sorted(set(b)-set(a)))
