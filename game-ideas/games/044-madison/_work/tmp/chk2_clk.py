import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R={r['n']:r for r in (json.loads(l) for l in open('raw.jsonl',encoding='utf-8')) if r['n']}
pat=re.compile(r".{0,70}(clock|reloj|relógio|horloge|Uhr(en)?\b|orolog|zegar|hodin|saat\b|saatler|시계|时钟|時鐘|钟表|鐘|找钟|時計|часы|часов|часам|часами).{0,70}", re.I)
for k in "N158 N165 N243 N285 N293 N296 N318 N357 N392 N422 N429".split():
    m=pat.search(R[k]['text'].replace('\n',' '))
    print(k,'::',m.group(0) if m else '(no match)')
