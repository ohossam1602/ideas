import json,re
rows=[json.loads(l) for l in open('/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf8')]
neg=[r for r in rows if r['kind']!='positive']; pos=[r for r in rows if r['kind']=='positive']
def show(name,p,w=70,which='NP'):
    for lab,rs in (('N',neg),('P',pos)):
        if lab not in which: continue
        hits=[(r['n'],[ (r['text'][max(0,m.start()-w):m.end()+w]).replace('\n',' ') for m in re.finditer(p,r['text'] or '',re.I)][:1]) for r in rs if re.search(p,r['text'] or '',re.I)]
        print('==',name,lab,len(hits))
        for h in hits: print('  ',h[0],h[1][0][:190])
import sys
show('gnomecry', r'(gnom|гном|侏儒|小矮人|地精|노움|ノーム).{0,120}(cry|scream|whin|wail|squeal|annoy|nois|sound|нoют|ныт|ныл|хны|плач|писк|раздраж|哭|吵|nerv|weinen|schrei|chor|grit|llor)|(cry|scream|whin|wail|squeal|annoy|nois|ныт|плач|писк|哭|吵|nerv|schrei|chor|grit).{0,80}(gnom|гном|侏儒|小矮人|地精)',60,'N')
show('näck', r'n[äaeo]c?k{1,2}en|näck|nacken|naecken|violin|fiddl|скрип|геиг|geige|小提琴|violon|skrzyp|바이올린|ヴァイオリン|バイオリン|keman|nokken|nøkk',70,'P')
