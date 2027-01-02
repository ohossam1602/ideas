import json,re,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
rows=[r for r in rows if r['n']]
def show(name,rx,kind=None,w=110):
    hits=[]
    for r in rows:
        if kind and r['n'][0]!=kind: continue
        mm=re.search(rx,r['text'],re.I)
        if mm:
            s=max(0,mm.start()-w); hits.append((r['n'],r['language'],r['text'][s:mm.end()+w].replace('\n',' ')))
    print('==',name,len(hits))
    for h in hits: print('  ',*h)
show('aquarium neg',r'aquarium|aquatic|acquario|acuario|aquário|аквариум|акваріум|океанариум|水族|수족|아쿠아|akvaryum|akwarium|水槽','N')
show('ladder/escalator/climb neg',r'ladder|escalator|climb|beam|rafters|escalera|échelle|escalier|escada|лестниц|эскалат|балк|梯|爬|계단|사다리|merdiven|leiter|treppe|arrampic','N')
show('dizzy',r'dizz|nause|motion sick|sick to|vomit|vertigo|headache|头晕|頭暈|晕|眩晕|тошн|укач|голова (круж|бол)|mal de (tête|mer)|mareo|marea|enjoo|übel|schwindel|kopfschmerz|멀미|어지|酔|mide|FOV')
