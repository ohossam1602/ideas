# one short line per negative review that may report a lost, broken or reset save (to be counted by eye)
import json,io,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(r"\bsav(e|es|ed|ing)\b|save ?file|corrupt|progress|\breset\b|wiped?\b|deleted|lost (all|every|hours)|everything (is )?(gone|lost)|spielstand|gespeichert|speicher|partida|guardad|sauvegarde|zapis|сохран|прогресс|kayıt|kaydet|silind|salv(ar|o|ei|amento)|progresso|存档|存檔|保存|セーブ|저장",re.I)
n=0
for r in rows:
    if r['kind']!='negative': continue
    m=pat.search(r['text'])
    if m:
        n+=1
        t=r['text'].replace('\n',' ')
        s=m.start()
        print(r['n'],t[max(0,s-45):s+55])
print('CANDIDATES',n)
