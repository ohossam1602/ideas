exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['N258']['text'].replace('\n',' '); i=t.lower().find('interactive'); print(t[max(0,i-200):i+200] if i>=0 else t[-500:])
