import json,sys
R={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl'):
    d=json.loads(l); R[d['n']]=d
for a in sys.argv[1:]:
    d=R[a]; print(f"[{a} {d['date']} {d['hours_then']}h {d['language']} {len(d['text'])}c]",d['text'].replace('\n',' '),'\n')
