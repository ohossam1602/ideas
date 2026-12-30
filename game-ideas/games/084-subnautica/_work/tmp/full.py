import json,sys
want=sys.argv[1:]
for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d.get('n') in want: print('#####',d['n'],{k:v for k,v in d.items() if k not in('review','text','n')} if len(want)<2 else '', '\n', d.get('review') or d.get('text'),'\n')
