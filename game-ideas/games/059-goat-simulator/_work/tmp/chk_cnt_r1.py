import json,re,pathlib
R=[json.loads(l) for l in open(r"D:\Omar Games\games\059-goat-simulator\_work\reviews\raw.jsonl",encoding="utf-8")]
neg=[d for d in R if d['kind']=='negative' and len(d.get('text') or '')>0]
pos=[d for d in R if d['kind']=='positive']
crash=re.compile(r"crash|freez|froze|won'?t (start|launch|load|run|open)|doesn'?t (start|launch|work|run|load|open)|not (start|launch|work|run|load)|black screen|lag|fps|frame ?rate|stutter|optimi|闪退|崩溃|卡顿|卡死|打不开|进不去|无法启动|黑屏|вылет|крашит|краш|лаг|тормоз|не запуска|зависа|фризит|çök|kasma|donuyor|açılmıyor|absturz|stürzt|ruckel|startet nicht|se cierra|no inicia|no abre|se traba|trava|não abre|fecha sozinho|plant|bug.{0,10}(start|launch)",re.I)
c=[d for d in neg if crash.search(d['text'])]
print("negatives:",len(neg),"crash/perf keyword hits:",len(c), "(%.0f%%)"%(100*len(c)/len(neg)))
late=[d for d in neg if d['date']>='2024-10']
cl=[d for d in late if crash.search(d['text'])]
boring=re.compile(r"bor(ed|ing)|repetit|same (joke|thing)|gets? old|dull|one.?joke|无聊|没意思|重复|скучн|надоед|однообраз|sıkıcı|sıkıld|langweil|aburr|repetiti|enjoativ|chato|ennuy|つまらない|飽き|지루",re.I)
bl=[d for d in late if boring.search(d['text'])]
print("negatives since 2024-10:",len(late),"crash/perf:",len(cl),"boring:",len(bl))
ba=[d for d in neg if boring.search(d['text'])]
print("boring keyword hits all:",len(ba))
child=re.compile(r"child(hood)?|kid|years? old|when i was|grew up|nostalg|little|童年|小时候|детств|в детстве|маленьк|çocuk|küçükken|kindheit|als kind|infancia|niñez|de pequeñ|de niño|infância|criança|enfance|子供|어렸",re.I)
ch=[d for d in pos if child.search(d.get('text') or '')]
ch_recent=[d for d in ch if d['date']>='2020']
print("positives:",len(pos),"childhood keyword hits:",len(ch),"from 2020:",len(ch_recent))
