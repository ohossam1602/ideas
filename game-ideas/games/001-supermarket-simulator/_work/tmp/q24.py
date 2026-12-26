exec(open('tmp/chk.py',encoding='utf-8').read())
for i,rx in [('P782','first|один|первы|primer'),('N136','x'),('P466','60|hour|час|小时|saat'),('P780','192'),('N1034','hour|heure|час|小时'),('P434','x')]:
    if i not in N: continue
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-150):m.end()+150] if m else t[:300])
