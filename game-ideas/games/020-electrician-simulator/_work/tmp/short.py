import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/020-electrician-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r['kind']=='negative']
pat=re.compile(r'too short|very short|so short|super short|extremely short|really short|way to+ short|short (game|story|campaign|play)|is short|game.{0,20}short|(little|not (a lot|much|enough)|lack(s|ing)?( of)?|no( more)?|barely any|hardly any) content|content.{0,25}(lack|little|limited|thin|short|missing)|not enough (to do|missions|jobs|levels)|few (missions|jobs|levels|tasks)|(\d+([.,]5)?|couple of|few) ?(hours|hrs)|h(ou)?rs? (of )?(game ?play|content)|ends? (abrupt|too)|abrupt(ly)? end|(finish|beat|complet)(ed)? (it|the game|everything|all|the story|the main).{0,20}(in|under|after|within)|коротк|мало (контента|заданий|миссий|уровней)|контента (мало|нет|не хватает)|за \d+([.,]5)? ?час|kr(ó|o)tk|ma[łl]o (zawarto|misji|zlece|kontentu)|(w )?\d+ ?godzin|zu kurz|sehr kurz|wenig (inhalt|content|auftr|zu tun)|stunden (durch|fertig|gespielt)|trop court|peu de (contenu|missions)|\d+ ?heures|muy corto|poco contenido|\d+ ?horas|curto|pouco conte|troppo corto|breve|pochi contenuti|\d+ ore|k[ıi]sa|az g[öo]rev|i[çc]erik (az|yok|yetersiz)|\d+ saat|短|内容(太)?少|內容(太)?少|任务(太)?少|太少|通关|通關|콘텐츠|짧|분량|短い|少ない|ボリューム',re.I)
B=[];A=[]
for r in rows:
    t=(r.get('text') or '').replace('\n',' ')
    m=pat.search(t)
    if not m: continue
    (B if r['date']<'2023-04-04' else A).append((r['n'],r['language'][:2],t[max(0,m.start()-45):m.end()+35]))
print('neg before',sum(r['date']<'2023-04-04' for r in rows),'hits',len(B),'| after',sum(r['date']>='2023-04-04' for r in rows),'hits',len(A))
mode=sys.argv[1] if len(sys.argv)>1 else 'count'
if mode in('before','after'):
    for n,l,c in (B if mode=='before' else A): print(n,l,'|',c)
