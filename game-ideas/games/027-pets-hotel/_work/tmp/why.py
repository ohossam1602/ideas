import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
T={'L7':r'sandbox|easy mode|difficulty|your own pace|at (my|your) own|only cats|choose','L8':r'daughter|\bson\b|\bkids?\b|child','L10':r'tutorial','L11':r'allerg(ic|y) to|can.t (have|own|afford)|don.t have (a )?(pet|dog|cat)|miss(ing)? my|passed away|apartment|fills the gap','L12':r'realistic|more real|registering|inputting','L14':r'funny|hilarious|laugh|\blol\b|haha',
'D4':r'slow|animation|takes (so |too )?(long|forever)','D5':r'abandon|no updates?|update|dev.{0,20}fix','D7':r'more (animals|breeds|pets|types)|hamster|birds?\b|variety','D8':r'build(ing)? (is|mode|system|while)|hard to build|frustrat.{0,40}build','D9':r'\bvet\b|groom','D10':r'price|expensive|overpriced|worth (the|it)|on sale','D12':r'\blag|fps|performance|optimi[sz]','D13':r'challenge','D15':r'co-?op|multiplayer|own (pet|dog|cat)|adopt|random events','D17':r'black screen|end of (the )?day|10 ?pm|day ends','D18':r'epilep|flash(ing|es)|lightning|lamps?\b','D19':r'save (file|game)|saves?\b.{0,30}(lost|gone|disappear)|cloud','D20':r'graphics|faces|people look|colou?rs|ugly'}
for k,rx in T.items():
    rx=re.compile(rx,re.I); got=[]
    for r in R:
        if r['language']!='english': continue
        t=(r['text'] or '').replace('\n',' '); m=rx.search(t)
        if not m: continue
        a=max(0,m.start()-110); s=t[a:m.end()+150]
        score=(2 if re.search(r'because|since|so that|\bas it\b|makes? (it|me|you)|feels?|\bwant|wish',s,re.I) else 0)+(1 if r['kind']=='negative' and k[0]=='D' else 0)
        got.append((score,r.get('helpful',0),r['n'],s))
    got.sort(key=lambda x:(-x[0],-x[1]))
    print('==',k,len(got))
    for _,_,n,s in got[:4 if k!='D9' else 3]: print(f'[{n}] {s}')
