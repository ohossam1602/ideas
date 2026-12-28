import json,re
R={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); R[('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(r['n']))]=r
for l in open('codes.txt'):
    a=l.split()
    if a and a[0][0] in 'NP' and 'BUG' in a[1:] and R[a[0]]['date']>='2025-11':
        print(a[0],R[a[0]]['date'][:7],R[a[0]]['language'],re.sub(r'\s+',' ',R[a[0]]['text'])[:230])
