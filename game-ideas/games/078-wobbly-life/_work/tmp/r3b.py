import json,re
P='/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl'
rows=[json.loads(l) for l in open(P,encoding='utf8')]
rx=re.compile(r'\bchat\b|text ?chat|voice|mikro|чат|聊天|语音|チャット|채팅|sohbet',re.I)
for r in rows:
    if r['n'].startswith('P'):
        t=' '.join(r['text'].split()); ms=list(rx.finditer(t))
        if ms: print(r['n'],r['date'],'|',' … '.join(t[max(0,m.start()-70):m.end()+70] for m in ms[:2]))
print('---- players')
rx=re.compile(r'(more|mehr|8|six|five|5|6|10|bigger|larger|extra).{0,25}(player|people|friend|spieler|leute|slot|person|lobb|group|server)|(player|people|max|limit|only|nur).{0,12}\b(4|four|vier)\b|4 ?人|四人|大人数|4 kişi',re.I)
for r in rows:
    if r['n'].startswith('P'):
        t=' '.join(r['text'].split()); ms=list(rx.finditer(t))
        if ms: print(r['n'],'|',' … '.join(t[max(0,m.start()-40):m.end()+40] for m in ms[:2]))
