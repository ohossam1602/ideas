exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['P156']['text']; i=t.find('I want my money back'); print(t[max(0,i-900):i+200])
