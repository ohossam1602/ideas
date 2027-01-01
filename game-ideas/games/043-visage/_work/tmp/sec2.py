import json,re
exec(open('judge.py').read())
rs=[json.loads(l) for l in open('../reviews/raw.jsonl')]
P=re.compile(r"(rakan|ракан|拉坎|라칸|hospital|больниц|医院|last (chapter|act|part)|final (chapter|act|part)|(chapter|chapitre|kapitel|cap[ií]tulo|챕터) ?(3|4|three|four|III|IV)|third chapter|fourth|第(三|四)章|tapes\b|кассет|录像带|second half|later (chapter|part)|後半|后半|dwayne'?s? (chapter|part))",re.I)
W=re.compile(r"(weak|worst|worse|bad|bor(ed|ing)|disappoint|least|less|drop|fall|fell|rush|let ?down|annoy|tedious|hate|dislike|frustrat|not as|inferior|anticlim|slog|drag|pointless|short|flop|garbage|скучн|слаб|хуже|затянут|разочар|нудн|差|弱|烂|拖沓|逊|不如|赶|无聊|失望|下降|flojo|peor|aburrid|pior|fraco|fraca|menos|ennuy|déce|moins|langweil|schwäch|schlecht|enttäusch|약|재미없|아쉬|別|退屈|sıkıc|debol)",re.I)
for r in rs:
    if r['kind']!='positive' or int(r['n'][1:]) in YES['p-second']: continue
    t=r['text']; o=[]
    for m in P.finditer(t):
        s=t[max(0,m.start()-110):m.end()+120]
        if W.search(s) and (not o or m.start()>last+200): o.append(re.sub(r'\s+',' ',s)); last=m.start()
    if o: print(r['n'],' || '.join(o[:2])[:420])
