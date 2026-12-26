import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
def cnt(name,pat,kind,show=0):
    r=re.compile(pat,re.I)
    hits=[d for d in rv if d['kind']==kind and r.search(d['text'])]
    print(f'{name} [{kind}] {len(hits)}')
    for d in hits[:show]:
        m=r.search(d['text'])
        t=d['text']
        print('    ',d['n'],t[max(0,m.start()-80):m.end()+80].replace(chr(10),' '))
    return hits
charity=r'donat|charit|real[- ]?(life )?(animal )?shelter|spende|wohlt\u00e4t|tierheim.{0,30}(geld|unterst)|пожертв|благотворит|приют.{0,40}(помог|деньг)|捐|寄付|bağış|doaç|doaca|darowiz|wspar|donaci|solidar|bienfaisan|reverse|beneficen|救助'
h=cnt('charity/studio-heart',charity,'positive',60)
print('--- wide')
wide=r'proceeds|part of (the )?(money|profit|sales|income)|money (goes|go) to|donate[sd]? (to|money)|donating|supports? (real )?(animal )?shelters|schronisk|dochod|przekaz|erl\u00f6s|收益|捐款给|捐给|寄付|bağış|пожертвова|благотворит|реальн\w+ приют|настоящ\w+ приют|real (animal )?shelter|dev(eloper)?s?.{0,60}(care|update|patch|respond|answer|listen|support)|разработчик\w*.{0,60}(помо|обнов|исправ|отвеч)|twórc\w*.{0,60}(wspier|pomag|aktualiz|poprawia)|entwickler.{0,60}(update|patch|antwort|spende)|开发者|制作组.{0,30}(更新|修)|geliştirici'
h=cnt('wide charity or devs','(?:'+wide+')','positive',80)
