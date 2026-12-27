import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl')]
p=re.compile(r"motion.?sick|nause|dizz|headache|vertigo|晕|暈|眩晕|酔|укач|тошн|затошн|стошн|멀미|어지러|mareo|marea|mareé|enjoo|übel|schlecht wird|mal de tête|nausé|chóng mặt|bulant|baş ağrı|เวียน|мута|голова (кру|бол)|kinetos|cinetos",re.I)
for r in R:
    m=p.search(r['text'])
    if m: print(r['n'],re.sub(r'\s+',' ',r['text'][max(0,m.start()-45):m.end()+45]))
h=sorted(r['hours_then'] for r in R if r['n'][0]=='P' and r.get('hours_then'))
print(len(h),[h[int(len(h)*q)] for q in(.1,.25,.5,.75,.9)])
