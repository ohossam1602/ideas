exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['N948']['text'].replace('\n',' ')
m=[m.start() for m in re.finditer(r'megastore|dlc|pack',t,re.I)]
print(len(t), [t[max(0,i-200):i+200] for i in m][:4])
for r in R:
    if r['kind']=='negative' and re.search('megastore',r['text'],re.I): print(r['n'], r['date'], r['text'].replace('\n',' ')[:1][:0])
