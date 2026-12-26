import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
p=re.compile(r'dizz|nause|motion.?sick|sick(ness)? from|headache|3D酔|酔|晕|暈|眩|멀미|어지|укач|тошн|головокруж|schwindel|übel|vertige|nausée|mareo|enjoo|tontura|náusea|mdli|mdłoś|zawroty|bulant|mide|začk',re.I)
for n in ['N11','N226','P55','P327','P767']:
    t=rv[n]['text']
    ms=list(p.finditer(t))[:2]
    print('==',n,rv[n]['language'])
    for m in ms: print('  ..',t[max(0,m.start()-80):m.end()+80].replace('\n',' '))
