import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
chat=re.compile(r'\bchat|voice ?(comm|over ip)|voip|\bmic\b|microphone|talk to (each other|your|other)|communicat|sprach|чат|語音|语音|聊天|ボイチャ|チャット|채팅|czat|sohbet|vocal',re.I)
h=[r['n'] for r in rows if chat.search(r['text'])]
print(len(h),h)
