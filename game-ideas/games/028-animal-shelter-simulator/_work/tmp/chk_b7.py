exec(open('chk_snip.py',encoding='utf-8').read().split("show('N60'")[0])
for n,p in [('P904',r'167|hours'),('N288',r'save'),('P897',r'ulcer|food|eat'),('P284',r'worm|painkill|pill|scissor|shampoo|cabinet|oxygen|glass'),('P466',r'controller|button')]:
    t=rv[n]['text']
    for m in list(re.finditer(p,t,re.I))[:2]:
        print('==',n,'..',t[max(0,m.start()-150):m.end()+170].replace('\n',' '))
