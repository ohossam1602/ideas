import json,re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in R if r['kind']=='positive' and r.get('n')]
neg=[r for r in R if r['kind']=='negative' and r.get('n')]
print('texts',len(pos),len(neg))
def cnt(rs,pat):
    p=re.compile(pat,re.I)
    return sum(1 for r in rs if p.search(r.get('text') or ''))
print('neg dog', cnt(neg, r'\bdog|\bpupp|\bpooch|собак|пёс|пес\b|狗|犬|개|köpek|cão|cachorro|perro|chien|hund|pies\b|песик'))
print('pos dog', cnt(pos, r'\bdog|\bpupp|\bpooch|собак|пёс|пес\b|狗|犬|개|köpek|cão|cachorro|perro|chien|hund|pies\b|песик'))
print('pos family/father', cnt(pos, r'family|father|\bdad\b|семь|отец|папа|爸|父|家人|家庭|family|famil|famille|padre|familia|pai\b|família|aile|baba|vater|familie|rodzin'))
print('pos film/cinema', cnt(pos, r'\bfilm|\bmovie|cinema|кино|фильм|电影|映画|영화|película|peli\b|filme|sinema'))
print('neg price words', cnt(neg, r'\$|price|expensive|short|hours?\b|refund|sale|worth|money|dollar|euro|€|£|дорог|цена|часа|коротк|价格|太短|小时|時間|値段|preço|caro|curto|horas|precio|corto|prix|court|heures|preis|kurz|stunden'))
print('both inside/limbo/playdead', cnt(pos+neg, r'\binside\b|limbo|playdead|плейдед|Инсайд|Лимбо'))
print('pos inside/limbo/playdead', cnt(pos, r'\binside\b|limbo|playdead|Инсайд|Лимбо'))
print('both mine/cave/tunnel', cnt(pos+neg, r'\bmine\b|\bmines\b|\bcave|tunnel|шахт|пещер|туннел|тоннел|矿|洞穴|坑道|洞窟|mina\b|mine de|caverne|grotte|cueva|caverna|höhle|mağara'))
print('neg chase', cnt(neg, r'chase|chasing|погон|追|chase|perseguição|persecución|poursuite|verfolg|kovalama'))
print('neg mine-ish', cnt(neg, r'\bmine\b|\bmines\b|\bcave|tunnel'))
print('pos no words/no ui', cnt(pos, r'no words|without words|wordless|no (ui|hud)|no interface|without (any )?(ui|hud|words)|no display|no text|без слов|无语言|没有文字'))
print('both WotW/Arrival/CE', cnt(pos+neg, r'war of the worlds|\barrival\b|close encounter|война миров|世界大战|接触'))
print('both beginning', cnt(pos+neg, r'beginning|\bintro|opening|first (\d+ )?(minutes|hour|half)|the start|начал|开头|开场|序章|초반'))
print('pos update/patch', cnt(pos, r'update|patch|обновл|更新|패치|actualiz|atualiz'))
print('pos endings', cnt(pos, r'\bending|\bendings|the end\b|концовк|结局|엔딩|final\b|finale'))
print('both powers/light', cnt(pos+neg, r'\bpowers?\b|\blights?\b|свет|сил|能力|光'))
print('neg stuck', cnt(neg, r'stuck|snag|clunky|janky|jank|clumsy|awkward|controls|control|collision|hitbox|movement|застр|управлен|неуклюж|操作|卡|手感|controle|control(es)?|contrôle|Steuerung|steuerung|kontrol'))
