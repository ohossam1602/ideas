exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['P774']['text'].replace('\n',' ')
for m in list(re.finditer(r'50|开车|市场|批发',t))[:5]:
    print(t[max(0,m.start()-80):m.end()+120],'\n --')
t=N['P853']['text'].replace('\n',' '); print('P853:',t[:500])
t=N['P810']['text'].replace('\n',' '); i=t.find('라이센스'); print('P810:',t[i:i+250])
t=N['P490']['text'].replace('\n',' '); print('P490 has 3x:', '3倍' in t)
