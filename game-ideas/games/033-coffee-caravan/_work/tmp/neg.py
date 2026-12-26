import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r.get('n') and r['kind']=='negative']
pats={'controls':r'control|keyboard|\bkeys?\b|mouse|wrong|button|hold(ing)?\b|clunk|wrist|\bhands?\b|操作|手感|鼠标|滑鼠|按键|按鍵|键盘|鍵盤|拿错|拿錯|キー|マウス|조작|마우스|키보드|clavier|souris|tasten|maus|steuerung|teclado|rat[oó]n|управлени|мыш',
'content':r'content|short|more (recipes|levels|maps|stuff|variety)|too little|not (much|enough)|lack|price|worth|expensive|hours|内容|內容|太短|价格|價格|不值|콘텐츠|컨텐츠|분량|가격|ボリューム|値段|価格|contenido|precio|contenu|prix|inhalt|preis|коротк|контент|цен'}
for k,p in pats.items():
    c=re.compile(p,re.I); hit=[]
    for r in R:
        t=re.sub(r'\s+',' ',r['text']); m=c.search(t)
        if m: hit.append((r['n'],t[max(0,m.start()-25):m.end()+25]))
    print('==',k,len(hit))
    print(' / '.join('%s:%s'%h for h in hit))
