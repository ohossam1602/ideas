import json,re
B='/home/user/gmwork/games/088-sons-of-the-forest/_work/'
rows=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
shown=json.load(open(B+'tmp/shown.json'))
L={'english':'en','schinese':'zh','tchinese':'zht','turkish':'tr','french':'fr','russian':'ru','koreana':'ko','brazilian':'br','spanish':'es','latam':'la','german':'de','polish':'pl','japanese':'ja','italian':'it','ukrainian':'uk','czech':'cs'}
def clean(t):
    t=re.sub(r'\[/?(h\d|b|i|u|list|olist|\*|table|tr|td|th|hr|strike|spoiler|quote|code|noparse)[^\]]*\]',' ',t)
    t=re.sub(r'\s+',' ',t)
    t=re.sub(r'(.)\1{5,}',r'\1\1\1',t)
    t=re.sub(r'[\u2500-\u259f\u2800-\u28ff]{2,}',' ',t)
    return t.strip()
def items(k):
    for r in rows:
        if r['n'][0]!=k: continue
        n=int(r['n'][1:]); t=clean(r['text']); pre=''
        if k=='N' and n<=90:
            c=shown.get(r['n'],0)
            if not c: continue
            t='…'+t[-(c+30):]
        yield f"[{r['n']} {r['date'][:7]} {r['hours_then']:g}h {L.get(r['language'],r['language'])} +{r['helpful']}{' EA' if r['early_access'] else ''}] {t}"
for k in 'NP':
    cur='';i=1
    def w():
        global cur,i
    for s in items(k):
        while s:
            room=29000-len(cur)
            if len(s)<=room or len(cur)<20000 and len(s)>room and len(s)<6000 and False:
                cur+=s+'\n'; s=''
            elif len(cur)<15000:
                cur+=s[:room]+'\n'; s='(cont) '+s[room:]
                open(B+f'tmp/{k}-{i:02d}.txt','w').write(cur); cur=''; i+=1
            else:
                open(B+f'tmp/{k}-{i:02d}.txt','w').write(cur); cur=''; i+=1
    if cur: open(B+f'tmp/{k}-{i:02d}.txt','w').write(cur)
    print(k,i)
