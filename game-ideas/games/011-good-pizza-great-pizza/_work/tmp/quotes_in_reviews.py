import re,sys
sys.stdout.reconfigure(encoding='utf-8')
out=[]
for line in open('../reviews.tsv',encoding='utf-8',errors='replace'):
    p=line.rstrip('\n').split('\t')
    if len(p)<8: continue
    n,kind,date,h,ht,lang,help_,text=p[0],p[1],p[2],p[3],p[4],p[5],p[6],'\t'.join(p[7:])
    if lang not in ('english','en'): continue
    t=text.replace('\\n',' ')
    for m in re.finditer(r'["“”]([^"“”]{14,220})["“”]',t):
        q=m.group(1).strip()
        if re.search(r'\b(pizza|topping|sauce|cheese|dough|slice|cut|olive|onion|mushroom|pepperoni|meat|fish|veg|fruit|garden|ocean|sea|bake|crust|half|egg|everything|za)\b',q,re.I):
            out.append((n,date,q))
seen=set()
for n,d,q in out:
    k=q.lower()[:40]
    if k in seen: continue
    seen.add(k)
    print(n,d[:7],'|',q)
print(len(seen))
