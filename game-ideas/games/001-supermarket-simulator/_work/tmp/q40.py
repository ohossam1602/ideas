exec(open('tmp/chk.py',encoding='utf-8').read())
hits=[r for r in R if re.search('deck',r['text'],re.I) and r['kind']=='negative']
print(len(hits), [(r['n'],r['date']) for r in hits])
