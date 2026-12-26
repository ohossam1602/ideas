import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
d={(('P' if r['kind']=='positive' else 'N')+str(r['n']).lstrip('PN')):r for r in rows}
obj=re.compile(r'plac|rotat|position|object|decor|item|stone|rock|hard to|difficult|manip|objet|objekt|предмет|декор|расстав',re.I)
for k in ['N19','N20','N43','N54','N72','N85','N110','N145','N152','N184']:
    t=(d[k]['text'] or '').replace(chr(10),' ')
    out=[]; last=-999
    for m in obj.finditer(t):
        if m.start()-last>120:
            out.append(t[max(0,m.start()-50):m.end()+70]); last=m.start()
        if len(out)==4: break
    print(k,len(t),'|',' // '.join(out))
