exec(open('tmp/chk.py',encoding='utf-8').read())
for r in sorted(R,key=lambda r:-r['helpful'])[:8]:
    print(r['n'],r['helpful'],r['language'],r['text'][:200].replace('\n',' '))
print('--- bat in negative')
rx=r"\bbat\b|baseball|бит[ауойы]|бейсбол|\bbate\b|batte|taco de beisebol|棒球|球棒|バット|sopa|beyzbol|schläger"
p=re.compile(rx,re.I)
hits=[r for r in R if r['kind']=='negative' and p.search(r['text'])]
print(len(hits))
for r in hits[:30]:
    m=p.search(r['text']); print(r['n'],r['text'][max(0,m.start()-60):m.end()+60].replace('\n',' '))
