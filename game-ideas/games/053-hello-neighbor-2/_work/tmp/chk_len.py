import json, re
verb = r'(i (beat|finished|completed|100%|got through)|took me|it took|beat (it|the game|this)|finished (it|the game|this)|completed (it|the game)|прош[её]л|прошла|прошли|me (pas[eé]|demor)|lo (pas[eé]|termin)|fini le jeu|durchgespielt|bitirdim|通关|cleared)'
hrs = r'(\d+(?:[.,]\d)?(?:\s*(?:-|to|до|–)\s*\d+(?:[.,]\d)?)?)\s*(?:-?\s*)(h\b|hr|hrs|hour|час|ч\b|horas|heures|stunden|saat|小时|小時)|(two|three|four|five|six|2|3|4|5|6)\s*(hours|hour|часа|часов)'
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
out=[]
for d in rows:
    if not d.get('n'): continue
    t=d['text']
    for m in re.finditer(verb,t,re.I):
        w=t[max(0,m.start()-60):m.end()+90]
        h=re.search(hrs,w,re.I)
        if h:
            out.append((d['n'],d.get('hours_then'),w.replace('\n',' ')))
            break
print(len(out))
for n,ht,w in out: print(n,ht,'|',w[:160])
