import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r.get('n','').startswith('P')]
done=re.compile(r'blue[ \-_]?knee|blueknee|blue kn|blue nees|blues knees|blueknes|blu[ \-]?knee|син\w* колен|колен\w* син|синеколен|голуб\w* колен|blau\w* kni|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色.{0,3}膝|藍色.{0,3}膝|블루 ?니|파란 ?무릎|genoux? bleu|ginocchi\w+ blu|сині\w* колін|\bbk\b|knees',re.I)
loose=re.compile(r'блю|블루|ブルー|青い|蓝色|藍色|blue|bleu|azul|blau|blauw|mavi|niebiesk|синеньк|син(ий|яя|их|им|ие)|голуб|modr|k[eé]k',re.I)
for r in P:
    if not done.search(r['text']):
        for m in loose.finditer(r['text']):
            s=r['text'][max(0,m.start()-30):m.end()+30].replace('\n',' ')
            print(r['n'],'|',s); break
