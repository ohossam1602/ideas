import json,sys
sys.stdout.reconfigure(encoding="utf-8")
cap=int(sys.argv[1]); want=sys.argv[2:]
rows={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n']: rows[r['n']]=r
for w in want:
    r=rows[w]; t=' '.join(r['text'].split())
    print(f"[{r['n']} | {r['date']} | then {r['hours_then']} h total {r['hours_total']} | {r['language']} | helpful {r['helpful']} | funny {r['funny']}] {t[:cap]}\n")
