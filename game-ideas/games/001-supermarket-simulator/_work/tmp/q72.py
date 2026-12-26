exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'殴|叩[きくけい]|打人|打顾客|打客|揍|球棒|棒子|때리|때려|몽둥이|\bbats?\b|\bbate\b|bâton|frapper|schlag(en|t)? (die|den|kund)|prügel|hauen|golpea|pegar? (a |en )?(los |os |as )?client|bater n[ao]s|porrada|döv|vurabil|sopa|hit(ting)? (the |a )?(customer|people|shopper|thief|thieves|staff|worker|employee)|beat(ing)? (up )?(the )?(customer|people|shopper|thief|thieves|staff|worker|employee)|punch|бить|избить|отпинать|пнуть'
m=[r for r in R if r['kind']=='negative' and re.search(rx,r['text'],re.I)]
print(len(m), [r['n'] for r in m])
for r in m:
    t=r['text'].replace('\n',' '); mm=re.search(rx,t,re.I); print(r['n'],'|',t[max(0,mm.start()-70):mm.end()+60])
