import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
lim=int(sys.argv[1]); want=sys.argv[2:]
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in want:
    r=rows[n]; t=re.sub(r'\s+',' ',r['text'])
    print(f"[{n} {r['date'][:7]} {r['hours_then']:.0f}h/{r['hours_total']:.0f}h {r['language'][:4]} helpful {r['helpful']}{' refunded' if r['refunded'] else ''}] {t[:lim]}{' ...[+%d]'%(len(t)-lim) if len(t)>lim else ''}\n")
