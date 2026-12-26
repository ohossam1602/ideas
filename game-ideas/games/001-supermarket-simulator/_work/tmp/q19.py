exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=120):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,N[i]['kind'],'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH: '+t[:220])
around('N140','unity'); around('N203','21|9 ?pm|order'); around('N163','mod'); around('N929','mod'); around('N938','mod'); around('N977','mod'); around('N226','レイアウト|配置|明る|照明'); around('P103','a'); around('N7','a')
