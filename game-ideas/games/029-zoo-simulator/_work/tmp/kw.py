import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/029-zoo-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
def show(label,pat,lang=None,field='text',w=150,maxn=3):
    print('##',label)
    n=0
    for r in rows:
        if lang and r['language']!=lang: continue
        t=re.sub(r'\s+',' ',str(r.get(field) or ''))
        m=re.search(pat,t,re.I)
        if m:
            s=max(0,m.start()-w); print(f"  [{r['n']}|{r['language']}{'|FREE' if r['free'] else ''}] {t[s:m.end()+w]}")
            n+=1
            if n>=maxn: break
show('03 mid (de)',r'Mitte|H[äa]lfte','german')
show('03 circle (ru)',r'круг','russian',w=100)
show('05 builders',r'строител|bauarbeit|builder|ouvrier|budowla')
show('06 music fr',r'musi','french',w=160)
show('06 music pt',r'm[uú]sic','brazilian',w=160)
show('06 music pt2',r'm[uú]sic','portuguese',w=160)
show('06 music ru',r'музык','russian',w=220)
show('08 friends es',r'amig','spanish')
show('08 kids uk',r'дорос|діт','ukrainian',w=120)
show('08 surroundings de',r'Umgebung|Pflanzen|H[äa]user','german',w=160)
show('08 slave pt',r'escrav','portuguese')
show('08 slave br',r'escrav','brazilian')
show('09 boring hour de',r'Stunde','german',w=130,maxn=8)
show('09 cares fr',r'mangeoire|caresse|nettoy','french',w=170)
show('09 wait ru',r'ждать|жд[её]шь|капа','russian',w=150)
show('09 conditions de',r'Haltungsbedingungen|Bedingungen|ignoriert','german',w=170)
show('09 keepers de',r'Pfleger|einstellen|Tierpfleger','german',w=170)
show('09 visitors de',r'Besucher','german',w=170,maxn=6)
show('09 cycle de',r'Kreislauf|Teufelskreis|Gehege einzurichten|neues Gehege','german',w=200)
show('09 dev design',r'by design|repetitive and relaxing',field='developer_answer',w=100)
