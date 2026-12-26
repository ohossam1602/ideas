exec(open('tmp/chk.py',encoding='utf-8').read())
show(['N136'],3000)
show(['P72'],1)
r=N['P72']['text']
i=r.find('客'); print(r[i-200:i+300].replace('\n',' '))
