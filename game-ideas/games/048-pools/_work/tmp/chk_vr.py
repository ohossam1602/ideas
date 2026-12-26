import json,re,sys
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if str(r.get('n','')).startswith('N')]
P={'vr':r'\bVR\b|vr|quest|index|headset|hmd|steamvr|openxr|виар|ВР\b|브이알|ＶＲ',
'ch0':r'chapter ?#?0|chapter zero|level ?0|0#|lv ?0|0章|第零|零章|0챕|нулев|глав[ауы] 0|0 глав|capítulo 0|kapitel 0|chapitre 0',
'ch4':r'chapter ?#?4|4th chapter|level ?4|第四|4章|4챕|4 глав|глав[ауы] 4|capítulo 4|kapitel 4|chapitre 4|illusory|hidden (wall|door|passage|path)|fake wall|隠し|隐藏墙|空气墙'}
for k in sys.argv[1:]:
    p=re.compile(P[k],re.I)
    hit=[r for r in neg if p.search(r['text'])]
    print('###',k,len(hit))
    for r in hit:
        t=r['text']; m=p.search(t)
        print(r['n'],r['date'],t[max(0,m.start()-160):m.end()+200].replace('\n',' '))
