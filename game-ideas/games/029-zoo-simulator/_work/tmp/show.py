import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows={str(r['n']):r for r in (json.loads(l) for l in open('D:/Omar Games/games/029-zoo-simulator/_work/reviews/raw.jsonl',encoding='utf-8'))}
for n in sys.argv[1:]:
    r=rows[n]; t=re.sub(r'\s+',' ',r['text'])
    print(f"[{n}|{r['language']}|{r['hours_then']}/{r['hours_total']}h|free={r['free']}|refund={r['refunded']}|help={r['helpful']}] {t[:2200]}")
