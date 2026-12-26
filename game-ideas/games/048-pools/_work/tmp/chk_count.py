import json,re,sys
rows=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if str(r.get('n','')).startswith('N')]
pos=[r for r in rows if str(r.get('n','')).startswith('P')]
pats={
'repeat':r'repeat|repetit|repetiv|monoton|over and over|same (room|thing|stuff|tile|wall|texture|asset|environment|area|corridor|hall|few|3|three|type|kind|shit|place|pool|look)|\bsamey\b|reuse|recycl|nothing new|copy[- ]?past|重复|单调|雷同|千篇一律|审美疲劳|一样的|однообраз|повтор|одно и то же|одинаков|同じ(よう|景色|部屋|様)|単調|繰り返|代わり映え|반복|똑같|단조|wiederhol|eintönig|immer gleich|répétit|monotone|tekrar|sürekli aynı|repetit|monótono|mesma coisa|lo mismo',
'statue':r'statue|mannequin|manequin|mannikin|doll|sculpt|figure|dummy|dummies|人偶|雕像|假人|模特|人形|마네킹|조각상|статуи|стату|манекен|マネキン|彫像|heykel|estatua|estátua|manekin',
}
def cnt(name,group):
    p=re.compile(pats[name],re.I)
    return [r for r in group if p.search(r['text'])]
for name in sys.argv[1:]:
    n=cnt(name,neg); q=cnt(name,pos)
    print(name,'neg',len(n),'of',len(neg),'pos',len(q),'of',len(pos))
    print(' neg:',' '.join(r['n'] for r in n))
