import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
rx=re.compile(r"(ending|the end)\b.{0,60}(bad|sh[i1]t|suck|terrible|awful|stupid|garbage|trash|disappoint|dumb|rushed|horrible|crap|lame|worst|bs\b|bullshit)|(bad|sh[i1]tty|terrible|awful|stupid|garbage|disappointing|dumb|rushed|horrible|lame|worst).{0,30}\b(ending|end\b)|конц.{0,30}(плох|говн|ужас|туп|разоч|слаб|дерьм)|(плох|ужасн|туп|слаб|дурац|говн).{0,30}конц|sonu.{0,30}(kötü|saçma|berbat)|final.{0,30}(ruim|péssimo|malo|horrible)|結局|结局.{0,10}(烂|差|糟)|zakończen.{0,30}(słab|głup|kiep|beznadz|chuj)|ende.{0,20}(schlecht|bullshit|enttäusch)",re.I)
h=[r for r in N if rx.search(r['text'])]
print(len(h),'negative of',len(N))
