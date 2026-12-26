import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive']
pat=r'donat|charit|\bdevs?\b|develop|разработ|twórc|deweloper|entwickl|développ|desarroll|desenvolv|geliştir|yapımc|开发|制作组|制作者|开发组|開発|개발|기부|公益|慈善|良心|寄付|捐|schronisk\w* .{0,30}(pomag|wspier)|пожертв|благотв|spende|bağış|doaç|donaci|erlös|proceeds'
r=re.compile(pat,re.I)
h=[d for d in pos if r.search(d['text'])]
print('any mention of developers or donations in positive reviews:',len(h))
for d in h:
    m=r.search(d['text']); t=d['text']
    print(d['n'], t[max(0,m.start()-70):m.end()+90].replace(chr(10),' '))
