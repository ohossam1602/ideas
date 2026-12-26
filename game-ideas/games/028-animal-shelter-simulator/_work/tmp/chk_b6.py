exec(open('chk_snip.py',encoding='utf-8').read().split("show('N60'")[0])
for n in ['P700','P290']:
    print('--',n,rv[n]['text'].replace('\n',' '))
for n,p in [('P550',r'restablec|posici|reinici|botón|boton'),('N286',r'chinois|chinese|中文|caract|signes|symbol|texte')]:
    t=rv[n]['text']
    for m in list(re.finditer(p,t,re.I))[:3]:
        print('==',n,'..',t[max(0,m.start()-150):m.end()+150].replace('\n',' '))
    print('== ANSWER',n,(rv[n].get('developer_answer') or '')[:600].replace('\n',' '))
