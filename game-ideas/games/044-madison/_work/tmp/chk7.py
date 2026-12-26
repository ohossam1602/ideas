import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'blue[ \-_]?knee|blueknee|blue kn|blue nees|blues knees|blueknes|blu[ \-]?knee|син\w* колен|колен\w* син|синеколен|голуб\w* колен|блю[ \-]?ни|blau\w* kni|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色.{0,3}膝|藍色.{0,3}膝|블루 ?니|파란 ?무릎|genoux? bleu|ginocchi\w+ blu|сині\w* колін|ブルー ?ニー|(?<![A-Za-z])bk(?![A-Za-z])',re.I)
loose=re.compile(r'knees',re.I)
for k,n in (('P',992),('N',441)):
    S=[r for r in R if r.get('n','').startswith(k)]
    a=[r['n'] for r in S if rx.search(r['text'])]
    b=[r['n'] for r in S if loose.search(r['text']) and r['n'] not in a]
    print(k,'named',len(a),'bare knees extra',len(b),b)
