exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['P466','N636','P713','P906','N931','N779','N616','P642','N338','N810','N703','P582']:
    r=N[i]; print(i, 'then', r['hours_then'], 'total', r['hours_total'], end='; ')
