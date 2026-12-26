# usage: get.py N759 P93 ... : prints full texts (max chars with -m)
import json,io,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
a=sys.argv[1:]; m=1500
if a and a[0].startswith('-m'): m=int(a.pop(0)[2:])
for x in a:
    r=rows[x]; t=r['text'].replace('\n',' / ')
    print(f"## {x} helpful {r['helpful']} hours {r['hours_then']}/{r['hours_total']} {r['language']} {r['date']}\n{t[:m]}{' [...]' if len(t)>m else ''}\n")
