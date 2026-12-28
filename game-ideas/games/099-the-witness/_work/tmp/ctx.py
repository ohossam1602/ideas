import json,re
D={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl'):
    d=json.loads(l);D[d['n']]=d
Q=[('P606','ipad|tablet|phone|touch|mobile'),('P491','challenge|music|piece|king|song|挑战|Musik'),('P852','music|piece|song|record|音乐|曲|挑战'),('N922','music|piece|song|record|king|restless|anxi|nerv|Musik'),
('N956','antichamber'),('N351','the room'),('N74','the room'),('N723','the room'),('P149','door|timer|timed|time|Tür|treehouse|tree house'),('P3','platform|swamp|marsh|stuck|bog'),('N26','house|blueprint|floor|plan'),
('P764','challenge|music|king'),('P605','music|dream|challenge|king'),('P680','3 min|minute|random|panel'),('N958','epilep|warning|faq|flash'),('P345','launch|start|crash|boot|open'),('N66','platform|stuck|new game|restart'),
('P376','bug|glitch|challenge'),('N846','bug|glitch|challenge'),('N825','patch|challenge|ps4'),('P151','flute|statue|monast|wing|shadow|temple'),('N278','maze|above|hedge'),('N832','pillar|obelisk|search|missing|15 min|5 or 6|five'),
('N504','lift|elevator'),('P444','mermaid|hair'),('P45','mermaid'),('N29','offline'),('P255','ipad|iphone|ios|phone|mobile|touch'),('N712','ipad|ios|phone|mobile|touch')]
for n,p in Q:
    t=re.sub(r'\s+',' ',D[n]['text']);print(f"\n## {n} {D[n]['language']} {len(t)}")
    if len(t)<900: print(t);continue
    sp=[]
    for m in re.finditer(p,t,re.I):
        a,b=max(0,m.start()-220),min(len(t),m.end()+260)
        if sp and a<=sp[-1][1]: sp[-1][1]=b
        else: sp.append([a,b])
    if not sp: print('NO HIT', t[:300]); continue
    for a,b in sp[:9]: print(' >',t[a:b])
