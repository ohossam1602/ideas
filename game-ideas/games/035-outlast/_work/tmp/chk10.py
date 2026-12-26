import json,re,collections
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
rx=re.compile(r"\bshort|короткий|коротк|проход(ится|ил)? (игр\w+ )?за|kısa|curt[oa]|cort[oa]\b|\bkurz\b|zu kurz|krótk|太短|很短|短すぎ|짧|not (that |very )?long|(only|just|mere|less than|under) ?(\d|one|two|three|four|five|six)(-| to )?(\d)? ?(hours?|hrs)|\b[2-7] ?(hours|hrs)\b|[2-7] ?(часа|часов)|[2-7] ?(Stunden|horas|heures|godzin|saat)|price|full price|\$ ?20|20 ?\$|20 ?(dollars|bucks|euro|€)|€ ?20",re.I)
H=[r for r in N if rx.search(r['text'])]
print('candidates',len(H))
with open('../tmp/cand_len.txt','w',encoding='utf-8') as f:
    for r in H:
        ms=list(rx.finditer(r['text']))
        seg=[]
        last=-200
        for m in ms[:3]:
            s=max(0,m.start()-90)
            if s<last: continue
            seg.append(r['text'][s:m.end()+90].replace('\n',' '))
            last=m.end()+90
        f.write(f"{r['n']} {r['date']} :: "+' || '.join(seg)+"\n")
