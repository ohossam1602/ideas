import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf-8')]
pats={
'Little Nightmares':r'little ?night ?mare|小小[梦夢]魇|小小夢靨|小小噩梦|리틀 ?나이트|리나메|литл ?н|маленьк\w* кошмар|リトルナイトメア|\bLN ?[123]?\b',
'Inside':r'\binside\b|인사이드',
'Limbo':r'\blimbo\b|림보|лимбо|リンボ|地狱边境|地獄邊境',
'Brothers':r'brothers|兄弟：|双子传说|兄弟：双子',
'Plague Tale':r'plague ta|瘟疫传说|瘟疫傳說|플래그 테일',
'Röki':r'r[öo]ki\b',
'Unravel':r'unravel',
'Somerville':r'somerville',
'Planet of Lana':r'planet of lana',
'Reanimal':r'reanimal',
'Kena':r'\bkena\b',
'Edith Finch':r'edith|finch',
'Hellblade':r'hellblade|senua|塞纳|헬블',
'Skabma':r'sk[aá]bma',
'Through the Woods':r'through the woods',
'Northern Hymn':r'northern hymn|unforgiving',
'Mundaun':r'mundaun',
'Ico':r'\bico\b',
'Shadow of the Colossus':r'colossus|colossos',
'It Takes Two':r'it takes two|双人成行',
'Ori':r'\bori\b',
'Resident Evil':r'resident evil',
'Alice':r'alice|爱丽丝|алис',
'Tomb Raider':r'tomb raider|lara croft',
'Gris':r'\bgris\b',
'Stray':r'\bstray\b',
'Tunic':r'\btunic\b',
'Pan Labyrinth':r'pan.?s labyrinth|laberinto del fauno',
'Ghibli':r'ghibli',
'Dark Souls':r'dark souls',
'God of War':r'god of war|战神',
'Black Myth':r'black myth|黑神话',
'Among the Sleep':r'among the sleep',
'Uncharted':r'uncharted',
}
for k,p in pats.items():
    n=[r['n'] for r in rows if r['kind']=='negative' and re.search(p,r.get('text') or '',re.I)]
    q=[r['n'] for r in rows if r['kind']=='positive' and re.search(p,r.get('text') or '',re.I)]
    print(f"{k}: neg {len(n)}, pos {len(q)} | {' '.join(n[:12])} | {' '.join(q[:14])}")
