import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
a=re.compile(r'achievement|erfolge|errungenschaft|succ[eè]s|logro|conquista|достижени|ачивк|成就|実績|업적|osiągni|başarım',re.I)
b=re.compile(r'setting|difficult|easy|easier|einstellung|schwierigkeit|langsam|réglage|difficult|ajuste|dificultad|настройк|сложност|设置|難易|设定|설정|난이도|ustawie|trudno|ayar',re.I)
for d in rv:
    t=d['text']
    if a.search(t) and b.search(t):
        for m in a.finditer(t):
            s=t[max(0,m.start()-150):m.end()+150]
            if b.search(s):
                print(d['n'],d['date'],d['language'][:3],'|',s.replace('\n',' '));break
