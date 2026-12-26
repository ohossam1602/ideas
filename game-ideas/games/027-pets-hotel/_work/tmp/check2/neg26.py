import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(r'(?i)updat|patch|fix|abandon|devs?\b|develop|years?|never|still|разраб|обнов|исправ|меня|никогда|aktualis|behoben|seit|jahre|更新|修复|维护|año|arregl|aktualiz|napraw|oprav')
for l in open(r'D:\Omar Games\games\027-pets-hotel\_work\reviews\raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['date'].startswith('2026') and r['kind'].startswith('neg'):
        t=r['text']; ms=[m for m in rx.finditer(t)][:3]
        print(r['n'],r['language'][:4],len(t),'|',(' || '.join(t[max(0,m.start()-70):m.end()+70].replace('\n',' ') for m in ms) if ms else t[:160].replace('\n',' ')))
