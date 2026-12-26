exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['P301']['text']; i=t.find('1센트'); print(t[max(0,i-200):i+150] if i>=0 else 'no')
for i in ['P707','P288']: print(i, N[i]['language'], N[i]['helpful'])
