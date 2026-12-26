import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
lim=int(sys.argv[1]); want=sys.argv[2:]
rev={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    try: r=json.loads(line)
    except Exception: continue
    rev[r['n']]=r
for w in want:
    r=rev[w]; t=' '.join(r['text'].split())
    print(f"## {w} {r['language']} {r['date']} helpful {r['helpful']} len {len(t)}\n{t[:lim]}{' ...' if len(t)>lim else ''}")
