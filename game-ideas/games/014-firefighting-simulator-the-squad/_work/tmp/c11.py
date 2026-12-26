import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows={r['n']:r for r in rows if r.get('n')}
chat=re.compile(r'\bchat|voice ?(comm|over ip)|voip|\bmic\b|microphone|talk to (each other|your|other)|communicat|sprach|чат|語音|语音|聊天|ボイチャ|チャット|채팅|czat|sohbet|vocal',re.I)
ks='N5 N12 N32 N38 N40 N105 N108 N140 N184 N189 N190 N194 N221 N222 N226 N248 N252 N259 N295 N322 N344 N477 N487 N510 N674 N687 N724 N772 N810 N939 P4 P48 P63 P68 P85 P91 P147 P306 P323 P351 P468 P524 P836 P865'.split()
for k in ks:
    t=rows[k]['text']; m=chat.search(t); a=max(0,m.start()-50)
    print(k, re.sub(r'\s+',' ',t[a:m.end()+50]))
