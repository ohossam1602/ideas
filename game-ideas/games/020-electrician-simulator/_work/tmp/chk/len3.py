import json,re
rx=re.compile(r"(\bshort\b(?![ -]?circuit)|\bshorter\b|content|not enough|too few|few (missions|jobs)|only \d+ (hours|h\b|missions|jobs)|\d+ ?(hours|hrs|h) (of|to|and)|demo|内容|时长|流程|太短|小时|мало|коротк|быстро|kısa|az görev|içerik|kurz|wenig|court|corto|contenido|contenuto|krótk|mało|curto|conteúdo|短|rövid)", re.I)
c={'pre':0,'post':0}; t={'pre':0,'post':0}
for line in open('../../reviews/raw.jsonl',encoding='utf-8'):
    o=json.loads(line); n=o.get('n','')
    if not n.startswith('N'): continue
    k='pre' if o.get('date','')<'2023-04-04' else 'post'
    t[k]+=1
    if rx.search(o.get('text','')): c[k]+=1
print('negative',t,'broad matches',c)
