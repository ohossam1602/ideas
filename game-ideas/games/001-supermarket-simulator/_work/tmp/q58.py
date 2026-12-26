exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'\bbat(s)?\b|baseball|beisbol|béisbol|beysbol|bejsbol|baisebol|bâton|battedr|taco de|\bbate\b|bát|бейсбол|\bбит(а|ой|у|ы|ке|кой|очк)|дубин|방망이|野球|バット|棒球|球棒|棍|Baseballschläger|Schläger|mazza|sopa\b|kij(em|a)? |pałk|hit (the |a |some )?(customer|people|thief|thieves|shoplift|Karen|kid|old)|beat (up )?(the )?(customer|people|thief|thieves|shoplift)|smack|whack|golpear|bater (em|nos)|избивать|избить|бить (покупател|клиент|вор|людей)|打(顾客|小偷|人)|殴'
pos=[r for r in R if r['kind']=='positive']
m=[r for r in pos if re.search(rx,r['text'],re.I)]
print(len(m), ' '.join(r['n'] for r in m))
extra=[r['n'] for r in m if r['n'] not in "P75 P135 P156 P238 P417 P475 P504 P535 P590 P658 P678 P707 P741 P793 P820 P824 P843 P571 P612 P777 P852".split()]
for i in extra:
    t=N[i]['text'].replace('\n',' '); mm=re.search(rx,t,re.I); print(i,'|',t[max(0,mm.start()-50):mm.end()+50])
neg=[r['n'] for r in R if r['kind']=='negative' and re.search(rx,r['text'],re.I)]
print('neg',len(neg),neg)
