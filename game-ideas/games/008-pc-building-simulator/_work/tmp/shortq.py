import json,re,glob,sys
sys.stdout.reconfigure(encoding='utf-8')
lang={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); lang[j['n']]=(j['language'],j['text'])
for p in sorted(glob.glob('[0-1][0-9]-*.md')):
    for n,line in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        qs=[m for m in re.finditer(r'"([^"]{2,200})"',line)]
        for m in qs:
            words=m.group(1).split()
            if len(words)>=4: continue
            after=line[m.end():m.end()+70]; before=line[max(0,m.start()-90):m.start()]
            c=re.search(r'\b([NP]\d{1,3})\b',after) or None
            if not c:
                cs=re.findall(r'\b([NP]\d{1,3})\b',before)
                code=cs[-1] if cs else None
            else: code=c.group(1)
            if not code or code not in lang or lang[code][0]=='english': continue
            if re.search(r'translat',after+before,re.I): continue
            exact=m.group(1).lower() in lang[code][1].lower()
            if exact: continue
            print(f'{p[:2]}:{n} {code}({lang[code][0]}) "{m.group(1)}" | ...{before[-50:]}|{after[:50]}')
