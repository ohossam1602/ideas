exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['P73','P116','P128','P135','P160','P171','P303','P309','P439','P480','P611','P613','P637','P794','P819','P933','P936','P958']:
    print(i, N[i]['text'].replace('\n',' ')[:200])
