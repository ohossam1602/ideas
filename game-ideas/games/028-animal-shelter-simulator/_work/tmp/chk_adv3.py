import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(r'\b(four|4|two|2) (\w+ )?(people|persons|applicants|applications|offers|candidates|adopters|letters|requests)\b|[2-4二两兩四] ?(个|位|個) ?(人|申请|申請|领养)|[24] ?명|(две|двух|два|четыре|четырех|4|2) (человек|кандидат|заявк|желающ)|(zwei|vier|2|4) (Bewerber|Anfragen|Interessenten|Leute)|(deux|quatre|2|4) (personnes|demandes|candidats)|(dos|cuatro|2|4) (personas|solicitudes|candidatos)|(duas|quatro|2|4) (pessoas|propostas|candidatos)|(dwie|cztery|2|4) (osoby|zgłosze|chętn)',re.I)
for d in rv:
    if d['date']>='2023-08-14':
        t=d['text']; m=pat.search(t)
        if m: print(d['n'],d['date'],'|',t[max(0,m.start()-100):m.end()+100].replace('\n',' '))
