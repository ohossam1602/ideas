import json,re
R={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
def p(k,pat,w=160):
    t=' '.join(R[k]['text'].split())
    ms=list(re.finditer(pat,t,re.I))
    if not ms: print(k,'NO HIT for',pat,'|',t[:w]); return
    m=ms[0]; print(k,'::',t[max(0,m.start()-w//2):m.start()+w])
p('P333',r'顧客|顾客|client|order|お客|店')
p('P497',r'client|relation|customer|lose|fail')
p('P1363',r'point|score|why|percent|%|評価|分')
p('P1183',r'spice|香料|스파이스|1\.5|1,5|half|bonus')
p('N518',r'pluck|trolley|ピンセット|拔|removing|remove')
p('N755',r'ten|10|dough|fly|flying')
p('N99',r'fly|doughnuts|90')
p('N109',r'26|level|five|5 times')
p('P1159',r'sıfır|0|zero|reset')
p('P87',r'15|second|croissant')
p('N63',r'arm|croissant|bagel')
p('P603',r'6|7|key|button|press')
p('P1177',r'\b6\b|\b7\b|key|space|button')
p('P1102',r'round|divid|분할|출구|입구|라운')
p('P1076',r'floor|床|drop|bug|落')
p('N9',r'下請|subcontract|卸|業者')
