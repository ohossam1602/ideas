import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
N=[d for d in R if d['kind'].startswith('neg')]
broad=r"(friend|multi|co-?op|online|server|host|join|connect|\blag|ping|port|together|split.?screen|local play|друг|мульти|кооп|сервер|подключ|лаг|порт|вместе|онлайн|сетев|联机|多人|朋友|连接|服务器|延迟|一起|房间|친구|멀티|서버|연결|렉|같이|arkadaş|çoklu|sunucu|bağlan|online|multi|koop|freund|mehrspieler|server|verbind|zusammen|マルチ|フレンド|友|接続|ラグ|鯖|サーバ|一緒|amigo|multijugador|servidor|conect|ami\b|amis|serveur|connex|multiplayer|znajom|serwer|połącz|kumpl|sieci|venn|kompis|multijoueur)"
tech=r"(crash|fps|frame|freez|corrupt|lost|bug|glitch|optimi|performance|save|вылет|краш|фпс|баг|лаг|тормоз|崩溃|闪退|帧|卡|掉|bug|튕|프레임|버그|렉|çök|donma|kasma|hata|absturz|ruckel|fehler|バグ|落ち|フリーズ|重い|cuelga|bug|plant|trav)"
print(sum(1 for d in N if re.search(broad,d['text'],re.I)))
print(sum(1 for d in N if re.search(tech,d['text'],re.I)))
