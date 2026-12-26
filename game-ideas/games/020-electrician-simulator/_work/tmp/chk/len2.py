import json,re,collections
rx=re.compile(r"(too short|very short|so short|short game|quite short|really short|bit short|little short|way short|is short|not enough content|lack of content|lacks content|little content|not much content|no content|content is (very )?(thin|small|lacking)|few missions|few jobs|not enough (missions|jobs|levels)|over (too )?(soon|quickly)|finished (it |the game )?in|beat (it|the game) in|completed (it |the game )?in|only \d+ (hours|missions|jobs|levels)|\d+ hours? (to|of) (finish|complete|gameplay|content)|too little|demo|太短|内容(太)?少|任务(太)?少|关卡(太)?少|流程(太)?短|时长(太)?短|小时就(通关|打完|玩完)|zu kurz|wenig (inhalt|aufträge|missionen)|demasiado corto|muy corto|poco contenido|pocas misiones|trop court|peu de (contenu|missions)|troppo corto|poco contenuto|za krótk|mało (misji|zadań|contentu|zawartości)|слишком корот|очень корот|мало (контента|заданий|миссий|уровней)|быстро (прош|заканч|кончил)|çok kısa|kısa sürüyor|az görev|içerik (çok )?az|kısa bir oyun|短すぎ|ボリュームが(少|足り)|muito curto|pouco conteúdo|poucas missões|rövid)", re.I)
pre=[];post=[]
for line in open('../../reviews/raw.jsonl',encoding='utf-8'):
    o=json.loads(line)
    n=o.get('n','')
    if not n.startswith('N'): continue
    m=rx.search(o.get('text',''))
    if not m: continue
    (pre if o.get('date','')<'2023-04-04' else post).append((n,o.get('date'),o.get('text','')[max(0,m.start()-70):m.start()+90].replace('\n',' ')))
print('before',len(pre),'after',len(post))
for x in pre: print(x[0],x[1],x[2][40:140])
