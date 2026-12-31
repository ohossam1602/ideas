import json,re
rows={r['n']:r for r in map(json.loads,open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')) if r['n']}
for n,rx in (('P125','広めのマップ'),('N496','我的世界|minecraft'),('P431','more than 4'),('P281','physics priority|sync')):
    t=' '.join(rows[n]['text'].split())
    for m in re.finditer(rx,t,re.I): print(n,t[max(0,m.start()-80):m.end()+120])
