exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['N565']['text']; i=t.lower().find('no scale'); print('N565:', t[max(0,i-200):i+100] if i>=0 else 'none:'+str(re.findall(r'"[^"]{3,60}"',t)))
