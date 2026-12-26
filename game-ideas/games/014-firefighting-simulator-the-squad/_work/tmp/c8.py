import json,re,datetime
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
pos=[r for r in rows if r['n'][0]=='P']; neg=[r for r in rows if r['n'][0]=='N']
print('pos',len(pos),'neg',len(neg))
top=sorted(pos,key=lambda r:-int(r.get('helpful') or 0))[:5]
print([(r['n'],r['helpful']) for r in top])
print('N38 helpful',[r['helpful'] for r in neg if r['n']=='N38'])
bd=re.compile(r'back ?draft|flash ?over|бэкдрафт|backdraught|バックドラフト|백드래프트|回燃|闪燃|閃燃',re.I)
print('backdraft pos',sum(1 for r in pos if bd.search(r['text'])),'neg',sum(1 for r in neg if bd.search(r['text'])))
d=[r for r in neg if '2021-01-01'<=str(r['date'])[:10]<='2021-10-31']
print('neg Jan-Oct 2021',len(d))
chat=re.compile(r'voice ?chat|text ?chat|in-?game chat|no chat|chat vocal|sprachchat|voicechat|voice comm|chat de voz|no mic|mikrofon|голосов|語音|语音|ボイスチャット|음성 ?채팅',re.I)
h=[r['n'] for r in rows if chat.search(r['text'])]
print('chat',len(h),h)
