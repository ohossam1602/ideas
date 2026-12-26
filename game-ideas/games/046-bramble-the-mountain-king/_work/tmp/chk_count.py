import json,re
P=r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
neg=[r for r in rows if str(r.get('n','')).startswith('N')]
pos=[r for r in rows if str(r.get('n','')).startswith('P')]
def c(pat,sel):
    rx=re.compile(pat,re.I)
    return [r['n'] for r in sel if rx.search(r.get('text',''))]
pats={
 'music': r"music|soundtrack|\bOST\b|sound ?track|музык|саундтрек|音乐|音樂|配乐|配樂|musik|música|musica|musique|muzyk|trilha sonora|banda sonora|음악|ost ",
 'little nightmares': r"little\s*nightmares?|маленьк\w* кошмар|小小梦魇|小小夢魘|リトルナイトメア|리틀 ?나이트|little nighmares|LN[ 12]\b|\bLN\b",
 'limbo': r"\blimbo\b|лимбо|地狱边境",
 'brothers': r"brothers[:,]? ?(a )?tale|a tale of two sons|two sons|兄弟",
}
for k,p in pats.items():
    n=c(p,neg); q=c(p,pos)
    print(k,"neg",len(n),"pos",len(q))
