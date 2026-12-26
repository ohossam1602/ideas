import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def s(n,n_chars=260):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    print(n,r['date'][:7],r['language'][:5],'|',r['text'].replace('\n',' / ')[:n_chars])
for n in ['N327','N76','N321','P324','N41','N98','N259','N418','N258','N417','N407','N150','N157','N172','N354','N105','N167','N396','P364','P893','N112','N180','N245','P103','P322','P86','N318','N339','N312','N305']:
    s(n)
