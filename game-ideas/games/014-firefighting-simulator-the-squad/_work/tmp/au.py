import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
for r in rows:
    t=r['text']
    if '{' in t and re.search(r'---\s*\{|\{\s*Graphics|\{\s*Game',t,re.I):
        m=re.search(r'\{[^}]*(Audio|Sound|Music|Áudio|Audi|Son|Звук|Аудио|Dźwięk|Musik|Ses)[^}]*\}[^\n]*\n((?:[^\n]*\n){0,7})',t,re.I)
        if m:
            sel=[l.strip() for l in m.group(2).split('\n') if re.search('[☑✅✔■☒✓🔳⬛🟩]|\[[xX]\]',l)]
            print(r['n'], sel[:1])
        else:
            print(r['n'],'form without audio line')
    elif re.search(r'(?m)^\s*(Audio|AUDIO)\s*[:\-–]?\s*$',t):
        print(r['n'],'other audio heading')
