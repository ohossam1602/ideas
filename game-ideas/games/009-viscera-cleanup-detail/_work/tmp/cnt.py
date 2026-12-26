import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def neg(d): return d['kind'].startswith('neg') and len(d['text'].split())+len(d['text'])>1
pats={
 'mp_problem': r"(can.?t (join|connect)|couldn.?t (join|connect)|unable to (join|connect)|not (able to )?(join|connect)|connect(ion|ing|ivity)?|server|port ?forward|\bports?\b|\blag|desync|host|invite|multiplayer (is )?(broken|not work|doesn|does not)|не (мог|может|получ|подключ)|подключ|сервер|лаг|порт|联机|连接|服务器|延迟|연결|서버|렉|bağlan|sunucu|gecik|verbind|接続|ラグ|conectar|servidor|serveur|połącz|serwer)",
 'explain': r"(tutorial|no (help|instructions?|explanation|guide)|not explain|doesn.?t (explain|tell)|never (explain|tell)|without any (help|explanation)|figure (it )?out|обучен|туториал|объясн|教程|教学|説明|チュートリアル|튜토리얼|설명|eğitim|anlat|öğret|erklär|explica|explicación|tutoriel|samouczek)",
 'crash': r"(crash|fps|frame ?rate|freez|corrupt|lost (my )?(save|progress)|save.{0,20}(lost|gone|broke)|вылет|краш|фпс|崩溃|闪退|帧|卡顿|튕|프레임|çök|donma|absturz|ruckel|落ち|フリーズ|cuelga|plant|trav)",
}
N=[d for d in R if d['kind'].startswith('neg')]
print('neg total',len(N))
for k,p in pats.items():
    c=[d for d in N if re.search(p,d['text'],re.I)]
    print(k,len(c))
P=[d for d in R if d['kind'].startswith('pos')]
pp={
 'coop': r"(friend|co-?op|multiplayer|together|buddy|buddies|mates|друг|вместе|кооп|朋友|联机|一起|친구|같이|arkadaş|beraber|freund|zusammen|フレンド|友達|友人|マルチ|amigo|juntos|ami(s|e)?\b|znajom|kumpl|kamar|přát|venn)",
 'story': r"(story|lore|secret|easter|bob\b|note|office|letter|news|сюжет|истори|пасхал|故事|剧情|彩蛋|스토리|비밀|hikaye|gizem|geschichte|story|ストーリー|物語|história|historia|histoire)",
 'calm': r"(relax|calm|zen|sooth|therapeut|podcast|music|chill|расслаб|медита|подкаст|музык|放松|解压|음악|힐링|편안|rahatla|dinlendir|entspann|落ち着|癒|relaj|relax|détend)",
}
print('pos total',len(P))
for k,p in pp.items():
    c=[d for d in P if re.search(p,d['text'],re.I)]
    print(k,len(c))
