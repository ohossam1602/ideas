import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open(r'D:\Omar Games\games\027-pets-hotel\_work\reviews\raw.jsonl',encoding='utf-8')]
up=re.compile(r'(?i)updat|patch|\bfix(ed|es|ing)?\b|abandon|dev(eloper)?s?\b.{0,40}(ignor|not|never|left)|years? (ago|later)|обновл|разраб|исправ|abandonn|mise à jour|corrig|actualiz|abandon|atualiz|aktualis|patchen|behoben|更新|修复|维护|업데이트|アップデート|güncel')
for y in ('2023','2024','2025','2026'):
    neg=[r for r in R if r['date'].startswith(y) and r['kind'].startswith('neg')]
    h=[r['n'] for r in neg if up.search(r['text'])]
    print(y,'negative',len(neg),'mention updates/fixes',len(h),h)
