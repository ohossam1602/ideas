import json,sys
D={}
for l in open(sys.path[0]+'/../reviews/raw.jsonl') if False else open('/home/claude/gmwork/games/093-dying-light/_work/reviews/raw.jsonl'):
    r=json.loads(l); D[r['n']]=r
for x in sys.argv[1:]:
    r=D[x]; print(f"[{x} {r['date'][:7]} {r['language'][:5]} {r['hours_then']:.0f}h] {r['text']}\n")
