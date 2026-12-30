import json,sys
L={r['n']:r for r in map(json.loads,open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl'))}
for a in sys.argv[1:]:
    n,_,o=a.partition('@');o=int(o or 0);t=L[n]['text'].replace('\n',' / ');print('==',n,L[n]['date'],t[o:o+int(__import__("os").environ.get("W","3600"))]);print()
