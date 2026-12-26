import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pats={
 'little nightmares': r'little\s*nightmare|littlenightmare|小小梦魇|小小夢魘|리틀\s*나이트메어|маленьки\w* кошмар|литл найтмер',
 'alan wake': r'alan\s*wake|алан\w? ?в[еэ]йк|алан уэйк|心灵杀手|心靈殺手|앨런\s*웨이크',
 'silent hill': r'silent\s*hill|сайлент|寂静岭|沉默之丘|사일런트',
 'battery/inhaler': r'batter|inhal|pila|bater[ií]|bombinha|батар|ингал|电池|電池|吸入|배터리|흡입|piles?\b|batterie|inhalateur|inhalador',
 'jump/climb': r'\bjump(?!\s*scare)|climb|saltar|salto de|sauter|grimper|springen|klettern|прыг|перелез|залез|跳|爬|점프|pular|escalar|trepar|skoc|wspina',
 'sale/price': r'price|sale|discount|precio|oferta|rebaja|prix|promo|solde|preis|angebot|цена|скидк|价|價|打折|가격|할인|preço|promoç|cena|zniżk',
 'short': r'\bshort|corto|court\b|kurz|коротк|短|짧|curto|krótk|breve',
 'sequel/hard mode': r'sequel|segunda parte|secuela|suite\b|fortsetzung|zweiten teil|продолж|втор\w* част|续作|續作|后续|후속|sequência|continuaç|hard mode|difficulty (option|setting|level|choice)|modo dif|dificultad|schwierigkeitsgrad|сложност|难度|難度|난이도|dlc',
}
for name,p in pats.items():
    rx=re.compile(p,re.I)
    pos=[r for r in rows if r['kind']=='positive' and rx.search(r['text'])]
    neg=[r for r in rows if r['kind']=='negative' and rx.search(r['text'])]
    print(f"{name}: {len(pos)} / {len(neg)}")
