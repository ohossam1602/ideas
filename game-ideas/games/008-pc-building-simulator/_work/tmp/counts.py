import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in open(r'D:\Omar Games\games\008-pc-building-simulator\_work\reviews\raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n') and (r.get('text') or '').strip()]
P = [r for r in rows if r['n'][0] == 'P']
N = [r for r in rows if r['n'][0] == 'N']
pats = {
 'teach': r'learn|teach|taught|educat|informative|knowledge|学到|学会|学习|了解|知识|科普|учи|науч|познав|узна|aprend|ensin|aprender|enseñ|lern|beigebracht|öğren|bilgi|uczy|naucz|dowied|배우|배웠|공부|勉強|学べ',
 'dream': r'dream|can.?t afford|cannot afford|poor|\bbroke\b|without (spending|money)|买不起|梦想|梦中|穷|мечт|не могу себе|денег нет|нет денег|sonho|sonh|pobre|sueño|traum|hayal|marzen|marzeń|드림|꿈|돈 ?없|夢',
 'calm': r'relax|chill|\bcalm|sooth|satisfy|zen\b|therapeut|解压|放松|治愈|消磨|打发时间|расслаб|успокаи|медитат|entspann|rahatlat|odpręż|relaks|relax|편안|힐링|시간 ?가는',
 'realparts': r'real (parts|brands|components|hardware|companies|names)|realistic|actual (parts|brands|components)|licensed|真实|正版|品牌|реальн\w* (комплектующ|бренд|желез|производител|компани)|настоящ\w*|реалистич|marcas? (reais|real)|pe[çc]as reais|realista|componentes? reales|echte[nr]? (teile|marken|komponenten|hersteller)|realistisch|gerçek(çi)?|prawdziw\w*|realistyczn|실제|現実',
 'shop': r'business|own (shop|store|company)|my (shop|store)|level up|reputation|经营|开店|老板|бизнес|мастерск|свой магазин|negócio|loja|Laden\b|eigene[sn]? (werkstatt|laden)|dükkan|işletme|sklep|firm[ęa]|가게|사장|経営',
 'crook': r'scam|crook|cheat|steal|stole|rip.?off|swindl|奸商|黑心|坑|偷|мошен|обман|барыг|жулик|golpe|trapace|estafa|timar|betrug|abzock|dolandır|oszu|krętacz|사기|용팔이|詐欺',
 'mail': r'e-?mails?|story|stories|characters?|humou?r|funny|joke|邮件|剧情|有趣|幽默|搞笑|письм|сюжет|юмор|смешн|hist[óo]ria|engra[çc]ad|gracios|divertid[ao]s? (los )?(correos|clientes)|lustig|witzig|geschichte|E-?Mails|hikaye|komik|śmieszn|fabuł|스토리|재밌는 메일|ストーリー',
 'music': r'music|radio|wallpaper|desktop (picture|background)|soundtrack|spotify|音乐|歌|壁纸|收音机|музык|радио|обои|m[úu]sica|r[áa]dio|papel de parede|Musik|Hintergrund|müzik|duvar kağıdı|muzyk|tapet|음악|배경 ?화면|壁紙|音楽',
 'updates': r'updat|更新|обновл|atualiz|actualiz|güncell|aktualiz|업데이트|アップデート',
 'tools': r'screw ?driver|electric|power ?tool|auto(matic)? (tool|screw|cable)|tool upgrade|电动|螺丝刀|自动|отв[её]ртк|шуруповерт|инструмент|chave de fenda|ferramenta|Schraubendreher|Werkzeug|tornavida|śrubokręt|wkrętar|드라이버|ドライバ',
 'easy': r'easy to (learn|play|pick|understand|get)|simple to|beginner.?friendly|family|上手|简单易|легко освоить|простой в освоении|fácil de (jogar|aprender)|leicht (zu )?(lernen|verstehen)|kolay|łatw\w* (do )?(nauk|zrozumi)|쉬워|家族',
 'lights': r'\brgb\b|light(s|ing)?\b|water ?cool|loop|workshop dlc|room|灯光|灯|水冷|подсветк|водян|водоблок|luzes|iluminaç|water cooler|Beleuchtung|Wasserkühl|ışık|su soğutma|podświetl|chłodzeni|조명|수랭|光る|水冷',
 'paste': r'thermal ?paste|thermal ?compound|\bpaste\b|硅脂|导热膏|散热膏|термопаст|pasta t[ée]rmica|W[äa]rmeleitpaste|Paste\b|termal macun|macun|pasta termo|past[ęay]\b|써멀|서멀|グリス',
 'slow': r'slow|tedious|boring to|takes (too )?long|one by one|every screw|慢|繁琐|麻烦|долг|нудн|медленн|утомит|lent[oa]|demora|cansativ|langsam|mühsam|nervig|yavaş|uzun sür|wolno|powoli|żmudn|느리|느려|지루|遅い|面倒',
}
for name, pat in pats.items():
    rx = re.compile(pat, re.I)
    p = sum(1 for r in P if rx.search(r['text']))
    n = sum(1 for r in N if rx.search(r['text']))
    print(f'{name:10s} P {p:4d} of {len(P)}   N {n:4d} of {len(N)}')
