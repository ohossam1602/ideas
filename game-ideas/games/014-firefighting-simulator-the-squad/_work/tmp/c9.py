import json,re,collections
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if str(r.get('n') or '').startswith('N')]
c=collections.Counter(str(r['date'])[:7] for r in neg if str(r['date'])[:4] in ('2021','2022'))
print(sorted(c.items()))
ab=re.compile(r'abandon|no (new )?(updates?|news|content)|dead game|left (it )?(to die|alone)|gave up|dropped|forgot|devs? (are )?(gone|dead)|no(t)? (been )?updated|never (got |been )?updated|update|упд|обновл|забро|aktualiz|atualiz|actualiz|mise à jour|mises à jour|güncelle|アップデート|업데이트|更新',re.I)
def cnt(a,b):
    d=[r for r in neg if a<=str(r['date'])[:10]<=b]
    return len(d), sum(1 for r in d if ab.search(r['text']))
print(cnt('2021-01-01','2021-10-31'), cnt('2021-02-01','2021-10-31'), cnt('2021-01-01','2021-09-30'))
