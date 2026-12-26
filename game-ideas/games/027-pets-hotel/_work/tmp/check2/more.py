import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open(r'D:\Omar Games\games\027-pets-hotel\_work\reviews\raw.jsonl',encoding='utf-8')]
A=r'(animals?|pets?|breeds?|species|critters?|creatures?|hamsters?|birds?|guinea|rodents?|reptiles?|snakes?|lizards?|horses?|parrots?|ferrets?|mice|rats?)'
rx=[r'\b(more|additional|new|add|adding|wish|hope|could|would|should|missing|lack\w*|variety|variation|few|only|limited|expand\w*)\b[^.!?\n]{0,60}\b'+A+r'\b',
 r'\b'+A+r'\b[^.!?\n]{0,60}\b(more|additional|added|add|missing|lacking|variety|variation|limited|few|would be|could be|future|update)\b',
 r'(mehr|weitere|neue|wenig|nur|fehlen)[^.!?\n]{0,50}(tiere|tierarten|rassen|arten|haustiere|hamster|vögel)|(tiere|tierarten|rassen|arten|haustiere|hamster|vögel)[^.!?\n]{0,50}(mehr|fehl|dazu|wünsch|cool wäre|schön wäre)',
 r'(больше|мало|не хватает|добав\w*|разнообраз\w*|новых|хотелось)[^.!?\n]{0,50}(животн|пород|питомц|зверей|зверят|хомяк|попуга|птиц)|(животн|пород|питомц|зверей|хомяк)[^.!?\n]{0,50}(мало|больше|добав|не хватает|разнообраз)',
 r'(plus|davantage|nouveaux?|nouvelles?|manque|ajouter?)[^.!?\n]{0,50}(animaux|espèces|races|hamsters)|(animaux|races|espèces)[^.!?\n]{0,50}(plus|manque|ajout)',
 r'(más|mas|nuevos?|nuevas|faltan?|pocas?|pocos?|agreg\w*|añad\w*)[^.!?\n]{0,50}(animales|mascotas|razas|especies|hámster)|(animales|mascotas|razas|especies)[^.!?\n]{0,50}(más|faltan|pocas|pocos|agreg|añad)',
 r'(mais|novos?|novas|faltam?|poucos?|poucas?|adicion\w*)[^.!?\n]{0,50}(animais|raças|espécies|pets|hamster)|(animais|raças|espécies|pets)[^.!?\n]{0,50}(mais|faltam|poucos|poucas|adicion)',
 r'(więcej|mało|brak\w*|dodać|nowych)[^.!?\n]{0,50}(zwierz|ras|gatunk|pupil|chomik)|(zwierz|ras|gatunk)[^.!?\n]{0,50}(więcej|mało|brak|dodać)',
 r'(更多|再多|增加|添加|太少|很少|单一|希望)[^。！？\n]{0,20}(动物|宠物|品种|種類|寵物|动物种类)|(动物|宠物|品种|寵物)[^。！？\n]{0,20}(更多|再多|增加|添加|太少|很少|单一|少)',
 r'(動物|ペット|種類)[^。\n]{0,20}(増|欲し|少な)',
 r'(동물|종류|품종)[^.\n]{0,20}(추가|적|더|다양)',
 r'(daha fazla|az|ekle\w*)[^.\n]{0,30}(hayvan|tür|cins)',
]
C=re.compile('|'.join('(?:'+x+')' for x in rx),re.I)
h=[]
for r in R:
    m=C.search(r['text'])
    if m:
        h.append(r['n']); print(r['n'],r['language'][:4],r['kind'][:3],'|',r['text'][max(0,m.start()-25):m.end()+45].replace('\n',' '))
print(len(h))
