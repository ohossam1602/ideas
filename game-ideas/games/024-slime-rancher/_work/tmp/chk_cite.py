import json,re
R={json.loads(l)['n']:json.loads(l) for l in open(r'D:/Omar Games/games/024-slime-rancher/_work/reviews/raw.jsonl',encoding='utf-8')}
cases={'N989':r'vanish|disappear|gone','N589':r'hot|proces|cpu|heat|warm','N133':r'fall|map|1\.0|release','N146':r'broke|update','N375':r'speed|promis|month|wait',
'N612':r'key|gate|stuck','N309':r'map|mark|pod|search','N420':r'教程|弹窗|提示','N252':r'tutor|подсказ|обуч|обуча|подска','N523':r'controller|gamepad|pad|手柄|геймпад',
'N583':r'controller|gamepad|pad|手柄|manette|mando','N599':r'controller|gamepad|手柄|manette|mando|joystick','N691':r'controller|gamepad|手柄|manette|mando|joystick|controle','N674':r'deck','N939':r'deck','N27':r'number|amount|how many|quantity',
'P272':r'dull|bored|new|area','P703':r'teleport|late','N109':r'price|sell|market','N254':r'цен|дешев|утк','N303':r'price|slime','N339':r'价|钱','P560':r'50|price|plort','N182':r'collector|100|slot|sell|walk'}
for k,rx in cases.items():
    t=R[k]['text']; m=re.search(rx,t,re.I)
    print(k, (t[max(0,m.start()-110):m.start()+110].replace(chr(10),' ') if m else 'NOMATCH '+t[:150].replace(chr(10),' ')))
