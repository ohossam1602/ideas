import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive']
ids=[d['n'] for d in pos]
bad=[i for i in ids if not re.fullmatch(r'P\d+',i)]
print('odd ids',len(bad),bad[:5],'dupes',len(ids)-len(set(ids)))
ns=[int(i[1:]) for i in ids if re.fullmatch(r'P\d+',i)]
print(min(ns),max(ns))
cute=r'cute|cutie|adorabl|sweet|lovely|precious|милы|милот|мил[оа]|прелест|очаров|可爱|可愛|萌|かわい|귀여|귀엽|süß|süss|niedlich|knuffig|putzig|mignon|tiern|lind[oa]s?\b|bonit|hermos|fofo|fofin|fofinh|fofur|fofis|słodk|urocz|tatlı|sevimli|roztomil|carin|dolci|schattig|söt|gulli|söpö|aranyos|cuki|милі|น่ารัก|dễ thương'
r=re.compile(cute,re.I)
love=(r'(love|loving|loved|adore|like|likes|liebt|j.adore|aime|amo\b|amas?\b|gusta|encanta|gosta|uwielbia|kocha|обож|люб|нрав|喜欢|喜歡|好き|좋아).{0,40}(animal|dog|cat\b|cats|pupp|kitten|pet\b|pets|horse|tier|hund|katz|chien|animaux|perr|gat[oa]|mascota|cach|animais|zwierz|hayvan|köpek|kedi|животн|собак|кошк|котик|питом|动物|動物|狗|猫|貓|宠|犬|동물|강아지|고양이)'
      r'|(animal|dog|cat|pet|horse)[ -]?lovers?|hayvansever|animalist|tierfreund|动物爱好|愛犬|愛猫|爱狗|爱猫')
r2=re.compile(love,re.I)
h=[d for d in pos if r.search(d['text']) or r2.search(d['text'])]
print(len(pos),len(h))
