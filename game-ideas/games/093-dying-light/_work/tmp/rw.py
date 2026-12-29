import json,re,sys
for l in open('/home/claude/gmwork/games/093-dying-light/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l)
    if d['n'] in sys.argv[1:]: print('##',d['n'],d['date'],re.sub(r'\s+',' ',d['text']))
