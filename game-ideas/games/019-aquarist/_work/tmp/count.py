import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and re.search(r'\w\w',r['text'] or '')]
neg=[r for r in rows if r['kind']=='negative']
calm=r'relax|chill|calm|cozy|cosy|peaceful|soothing|\bzen\b|rahat|entspann|détent|detend|relaj|tranquil|治愈|放松|休闲|解压|放鬆|療癒|療癒|リラックス|癒|편안|힐링|расслаб|успока|спокойн|медитат|sakin|huzur|relaks|uspokaj|wycisz|odpręż|ontspan|avslapp|relaxante|calmante'
place=r'plac(e|ed|ing|ement)|rotat|position|arrang|object control|turn(ing)? (the |an )?(object|rock|item|decor|stone)|摆放|放置|旋转|调整|platzier|drehen|dreh|positionier|placer|placement|tourner|colocar|girar|posicion|yerleştir|döndür|размещ|расстав|расположи|поворач|повернуть|вращ|배치|회전|回転|配置|ставить|поставить|umieszcz|obrac|ustawia|draai|plaats'
lesson=r'tutorial|tuto\b|tutoriel|tutoria|обучен|туториал|教程|教學|チュートリアル|튜토리얼|eğitim|samouczek|poradnik|einführ|handholding|hand holding|hand-holding'
clock=r'timer|time limit|time pressure|clock|day ?time|open(ing)? (the )?shop|deadline|in-game time|zeitdruck|zeit|uhr|minuter|chrono|temps|tiempo|часы|время|таймер|时间|時間|시간|zaman|czas|klok|tijd'
for name,pat,rs,label in [('calm (good reviews)',calm,pos,'223 of 958'),('placing (bad)',place,neg,'59 of 201'),('lessons (bad)',lesson,neg,'33 of 201'),('lessons (good)',lesson,pos,'39 of 958'),('red clock words (bad)',clock,neg,'16 of 201')]:
    p=re.compile(pat,re.I)
    hit=[('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN') for r in rs if p.search(r['text'] or '')]
    print(name,'manual:',label,'| mine:',len(hit),'of',len(rs))
    if name in ('lessons (bad)','red clock words (bad)'): print('   ',hit[:60])

print('--- broader')
broad=place+r'|control|clunky|fiddly|janky|steuerung|controles|commandes|управлен|操作|조작|kontrol|sterowan|besturing'
narrow=r'plac(e|ed|ing|ement) (the |a |an )?(rock|object|item|decor|stone|plant|thing|decoration|wood)|(rock|object|item|decor|stone|plant|decoration|thing)s? (is |are )?(hard|difficult|impossible|annoying)|rotat|placing|placement|position(ing)?'
for name,pat in [('broad',broad),('narrow-en-ish',narrow+r'|摆放|放置|旋转|platzier|drehen|placer|tourner|colocar|girar|yerleştir|döndür|размещ|расстав|поворач|вращ|배치|회전|回転|配置')]:
    p=re.compile(pat,re.I)
    for rs,l in ((neg,'bad'),(pos,'good')):
        hit=[r for r in rs if p.search(r['text'] or '')]
        print(name,l,len(hit),'of',len(rs))
