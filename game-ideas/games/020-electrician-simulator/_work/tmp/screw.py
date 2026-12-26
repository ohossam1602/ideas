import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/020-electrician-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(r'screw|solder|винт|шуруп|болт|пайк|паять|паяш|припо|螺丝|螺絲|焊|schraub|l[öo]t(en|stell|kolben)|\bvis\b|d[ée]viss|viss|soud(er|ure)|tornill|soldar|atornill|parafus|solda|śrub|[śs]rub|lutow|vida|lehim|나사|납땜|ネジ|はんだ',re.I)
neg=[r for r in R if r['kind']=='negative' and pat.search(r.get('text') or '')]
print(len(neg))
ted=re.compile(r'tedi|bor(ing|e)|annoy|slow|tir(ing|esome)|repetit|monoton|chore|grind|drudg|one by one|each (and every )?(screw|one|point)|every (single )?screw|too many|painful|exhaust|нудн|скучн|утомит|муторн|долго|однообраз|монотон|бесит|надоед|раздраж|каждый|无聊|麻烦|繁琐|重复|一个一个|一颗|慢|烦|累|枯燥|費事|麻煩|langweil|nerv|m[üu]hsam|ennuy|lent|fastid|aburr|cansa|chato|nudn|monoton|s[ıi]k[ıi]c[ıi]|yorucu|지루|귀찮|반복|面倒|退屈',re.I)
for r in neg:
    t=r['text'].replace('\n',' ')
    hits=[m for m in pat.finditer(t)]
    best=None
    for m in hits:
        a=max(0,m.start()-60); b=min(len(t),m.end()+60)
        if ted.search(t[a:b]): best=t[a:b]; break
    if best: print(r['n'],'|',best)
    else:
        m=hits[0]; print(r["n"],"~",t[max(0,m.start()-50):m.end()+50])
