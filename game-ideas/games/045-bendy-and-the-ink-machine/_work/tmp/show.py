import json, sys, re
want = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8')
for l in open('_work/reviews/raw.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if r['n'] in want:
        print(r['n'], r['language'], 'helpful', r['helpful'], ':', re.sub(r'\s+', ' ', r['text'])[:1400])
