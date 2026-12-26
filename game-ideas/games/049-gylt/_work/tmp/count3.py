import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
for name,p in {
 'guide+net': r'walkthrough|\bguide|guía|guia\b|гайд|攻略|공략|anleitung|soluce|google|youtube|internet|интернет|网上|網上|인터넷|netz\b|en línea|wiki|poradnik|\bsearch',
 'hardmode_only': r'hard(er)? mode|difficulty (option|setting|level|choice)s?|choose.{0,20}difficulty|no difficulty|modo dif|nivel de dificultad|niveles de dificultad|dificuldade|schwierigkeitsgrad|уров\w+ сложности|выбор\w* сложности|难度选|難度選|难度设|난이도 (선택|설정|조절)|niveau de difficulté',
 'repeat_tooltip': r'every time|tooltip|pop\s*-?\s*up',
}.items():
    rx=re.compile(p,re.I)
    pos=[r for r in rows if r['kind']=='positive' and rx.search(r['text'])]
    neg=[r for r in rows if r['kind']=='negative' and rx.search(r['text'])]
    print(f"{name}: {len(pos)} / {len(neg)}")
    if name=='guide+net':
        import random
        for r in pos[:6]:
            t=re.sub(r'\s+',' ',r['text']); m=rx.search(t); print('   ',r['n'],t[max(0,m.start()-70):m.end()+60])
