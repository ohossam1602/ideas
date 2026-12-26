import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
L=open('D:/Omar Games/games/001-supermarket-simulator/_work/notes.md',encoding='utf-8').read().split('\n')
ids=[]
for i in (130,137,145,152,159,169,179,188):
    l=L[i-1]
    m=re.search(r'(?:[Jj]ob|[Ww]ork)[^:;]*joke[^(P]*\(?~?\d*\s*\(?([^).;]*)',l)
    seg=re.search(r'((?:after my job|Work after work joke|Same as my job joke|[Ww]ork joke|Job joke)[^.]*)',l)
    s=seg.group(1) if seg else ''
    for n in re.findall(r'(?<![\d\[])P?(\d{2,3})(?!\d)',re.sub(r'\[[^\]]*\]|~\d+','',s)):
        if int(n)>18 and 'P'+n not in ids: ids.append('P'+n)
d={}
for l in open('D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); d[j['n']]=j
print(len(ids), ','.join(ids))
kw=re.compile(r'work|job|retail|cashier|staff|trabalh|emprego|caixa|trabaj|curro|travail|boulot|metier|métier|arbeit|jobb|lavoro|работ|касс|магазин|працю|上班|打工|工作|收银|超市|仕事|働|バイト|일|직|çalış|market|shop|store|mercado|supermerc|praca|prac[uę]',re.I)
for n in ids:
    t=d[n]['text'].replace('\n',' ')
    m=kw.search(t)
    a=max(0,(m.start() if m else 0)-60)
    print(n,d[n]['language'][:3],t[a:a+170])
