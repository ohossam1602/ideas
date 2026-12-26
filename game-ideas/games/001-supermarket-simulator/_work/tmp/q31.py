exec(open('tmp/chk.py',encoding='utf-8').read())
show(['N948','N954'],900)
for i in ['P86','P238']:
    r=N[i]; print(i,r['date'],r['hours_then'],r['language'])
show(['P86'],1200)
