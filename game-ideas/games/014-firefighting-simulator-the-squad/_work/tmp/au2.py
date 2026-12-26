import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
rows={r['n']:r for r in rows if r.get('n')}
keys=['N652','N764','P145','P169','P240','P361','P377','P391','P410','P536','P560','P577','P578','P952']
for k in keys:
    t=rows[k]['text']
    m=re.search(r'Audio[\s\S]{0,200}',t)
    if m:
        seg=m.group(0)
        sel=[l.strip() for l in seg.split('\n')[1:] if l.strip().startswith(('☑','✅','✔','■','☒','✓','🔳','⬛','🟩','[x]','[X]'))]
        print(k, sel[:1])
    else:
        print(k,'NO Audio word; lang=',rows[k]['language'], re.sub(r'\s+',' ',t)[:200])
