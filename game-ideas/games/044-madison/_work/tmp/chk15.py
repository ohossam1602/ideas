import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in ['N246','N427','N431','P30','N318','N100','N235','N105','N418','N258','N417','N407','N150','N157','N172','N354','N41','N98','N259','N404','N405','N318','N305','N440','N430','N167','N185','N151','N165','N428','N436','N361','N412','N125','P247','N440','N59','N178','P80','N441','N433','N108','N51','N375','P707','P734','N5','N202']:
    r=rows.get(n)
    if r: print(n,r['date'],r['language'],r['hours_then'],'h')
    else: print(n,'MISSING')
