import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
tags={}
for l in open('../tags-neg.txt',encoding='utf-8'):
    p=l.split()
    if p: tags[p[0]]=p[1:]
for r in rows:
    if str(r['refunded'])=='True' and r['kind']=='negative':
        t=re.sub(r'\s+',' ',r['text'])
        print(r['n'],r['hours_total'],'h',' '.join(x for x in tags.get(r['n'],[]) if not x.startswith('p')),'|',t[:110])
