exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N1066','N136','N203','P31','P756','N436','P691','N529','N328','P466','P974','N1034','P780','N1039']:
    r=N[i]; print(i, r['date'], 'then', r['hours_then'], 'total', r['hours_total'], end='; ')
