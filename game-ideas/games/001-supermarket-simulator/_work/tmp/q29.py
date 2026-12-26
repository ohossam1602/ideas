exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N328','N1086','P75','P356']:
    t=N[i]['text'].replace('\n',' ')
    for m in list(re.finditer(r'self.?check|самообс|самооб|10 ?%|(\b10\b)|ten |1/10',t,re.I))[:4]:
        print(i,t[max(0,m.start()-120):m.end()+160])
