import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r.get('n','').startswith('P')]
base=re.compile(r'blue[ \-_]?knee|blueknee|blue kn|blue nees|blueknes|blu[ \-]?knee|син\w* колен|колен\w* син|синеколен|голуб\w* колен|blau\w* kni|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色.{0,3}膝|藍色.{0,3}膝|블루 ?니|파란 ?무릎|genoux? bleu|ginocchi\w+ blu|сині\w* колін|\bbk\b|knees',re.I)
extra=re.compile(r'ブルー|ニーズ|膝|เข่า|modr\w+ kolen|k[eé]k t[eé]rd|\bknie|колен|колін|kolan|kolen|무릎|rodilla|joelho|genou|ginocch|\bdiz\b|블루',re.I)
b=[r for r in P if base.search(r['text'])]
e=[r for r in P if not base.search(r['text']) and extra.search(r['text'])]
print('base',len(b),'extra-only',len(e))
for r in e:
    m=extra.search(r['text']); t=r['text']; print(r['n'],r['language'],'|',t[max(0,m.start()-60):m.end()+60].replace('\n',' '))
# base matches that only match on bare 'knees' or bk
strict=re.compile(r'blue[ \-_]?knee|blueknee|blue kn|blue nees|blueknes|blu[ \-]?knee|син\w* колен|колен\w* син|синеколен|голуб\w* колен|blau\w* kni|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色.{0,3}膝|藍色.{0,3}膝|블루 ?니|파란 ?무릎|genoux? bleu|ginocchi\w+ blu|сині\w* колін',re.I)
o=[r for r in b if not strict.search(r['text'])]
print('strict',len(b)-len(o),'loose only',len(o))
for r in o:
    m=base.search(r['text']); t=r['text']; print(r['n'],r['language'],'|',t[max(0,m.start()-60):m.end()+40].replace('\n',' '))
