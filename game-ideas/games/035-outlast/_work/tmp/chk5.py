import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
P=[r for r in R if r['kind']=='positive' and r.get('text')]
def c(S,pat):
    rx=re.compile(pat,re.I); return sum(bool(rx.search(r['text'])) for r in S)
rep=r"repetit|repeat|same (thing|stuff|loop|formula|shit)|over and over|again and again|fetch quest|fetch.quest|однообраз|одно и то же|снова и снова|по кругу|монотон|бегай|tekrar|sıkıcı|mesm[oa] cois|repeti|monoton|wiederhol|powtarz|schemat|重复|一样|単調|繰り返し|반복"
print('rep neg',c(N,rep),'pos',c(P,rep))
lang=r"no chinese|chinese (language|support|translation)|没有中文|不支持中文|无中文|中文|汉化|türkçe (dil|yok|destek)|no turkish|турецк|украинск|no ukrainian|українськ|japanese translation|日本語(訳|字幕|化)"
print('lang neg',c(N,lang),'pos',c(P,lang))
vol=r"volume (slider|control|option)|music volume|separate (volume|sound|audio)|turn (the )?music (down|off)|sound slider|ползун|громкост|müzik ses"
print('vol neg',c(N,vol),'pos',c(P,vol))
help_=r"no weapon|can'?t fight|cannot fight|fight back|defenseless|defenceless|helpless|powerless|беспомощ|безоружн|оружи|дать отпор|savunmasız|silah|indefes|sem armas|无力|手无寸铁|无法反击|武器"
print('helpless pos',c(P,help_),'neg',c(N,help_))
