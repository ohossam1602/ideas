# repair: count positive reviews naming Blue Knees, show each hit
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'blue[ \-_]{0,3}knee|blue ?kn[ea]|blue nees|blues knees|blu[ \-]?knee|knees? (that )?(are|is) blue|син\w*[ \-]{0,3}(колен|коленк|коленоч|каленк)|(колен|коленк|каленк)\w*[ \-]{0,3}син|синеколен|синие чашечки|голуб\w*[ \-]{0,3}колен|blau\w*[ \-]{0,3}kni|blauknie|rodill\w*[ \-]{0,3}azu|joelh\w*[ \-]{0,3}azu|mavi[ \-]{0,3}diz|niebiesk\w*[ \-]{0,3}kolan|sine kol|modr\w*[ \-]{0,3}kolen|k[eé]k[ \-]{0,3}t[eé]rd|青い?膝|蓝膝|藍膝|蓝色.{0,4}膝|藍色.{0,4}膝|膝盖.{0,4}蓝|膝蓋.{0,4}藍|파란 ?무릎|푸른 ?무릎|블루 ?니|genoux?[ \-]{0,3}bleu|ginocchi\w*[ \-]{0,3}blu|син\w*[ \-]{0,3}колін|ブルーニー|blue kness|blueknees|เข่า(สี)?(ฟ้า|น้ำเงิน)|knee ?guy|rodillas? azules',re.I)
for k in (sys.argv[1:] or ['P']):
    hits=[r for r in R if r.get('n','').startswith(k) and rx.search(r['text'])]
    print(k,len(hits))
    for r in hits:
        t=r['text'].replace('\n',' ')
        m=rx.search(t)
        print(r['n'],r['language'][:3],'|',t[max(0,m.start()-70):m.end()+50])
