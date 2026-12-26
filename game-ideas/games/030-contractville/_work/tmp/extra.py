import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
A=re.compile(r'co-?op|multi-?player|multijoueur|multijugador|\bfriends?\b|\bfreund|\bkumpel|кооп|мультиплеер|друз|друг(ом|а)\b|联机|聯機|好友|朋友|フレンド|友達|マルチ|協力|친구|멀티|협동|arkada[sş]|amig[oa]s?\b|coopé|copain|\bamis?\b|znajom|kumpl|kamar[aá]d|\bhost\b|\bjoin|invite|einlad|beitret|приглаш|подключ|邀请|加入|참가|초대|davet|kat[iı]l|rejoindre|inviter|do[lł][aą]cz|zapro',re.I)
B=re.compile(r'connection error|connect|desync|sync|server|kick(ed)?\b|disconnect|verbindung|mitspiel|zu zweit|wife|husband|girlfriend|boyfriend|partner|соедин|сервер|рассинх|жен[аойу]\b|муж(ем)?\b|掉线|連線|连接|服务器|接続|切断|同期|서버|연결|sunucu|bağlant|e[sş]im|connexion|serveur|ma femme|conexi|servidor|po[lł][aą]czen|serwer|połącz',re.I)
n=0
for r in rows:
    if not re.match(r'N\d+$',r.get('n','')): continue
    if A.search(r['text']): continue
    m=B.search(r['text'])
    if m:
        t=r['text'].replace('\n',' '); a=max(0,m.start()-90); b=min(len(t),m.end()+110); print(r['n'],'|',t[a:b]); n+=1
print(n)
