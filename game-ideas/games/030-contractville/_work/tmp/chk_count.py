import json,re
R=[json.loads(l) for l in open(r'D:\Omar Games\games\030-contractville\_work\reviews\raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['kind']=='negative' and len(r['text'])>0]
pos=[r for r in R if r['kind']=='positive']
def c(rows,p):
    rx=re.compile(p,re.I|re.S); return sum(1 for r in rows if rx.search(r['text']))
coop=r"co-?op|multi-?player|with (my |a )?(friends?|wife|husband|boyfriend|girlfriend|partner|brother|sister|kids|son|daughter|dad|mom)|friends?\b|mit (freunden|meiner|meinem)|zu (zweit|viert|dritt)|koop|кооп|с друз|с другом|вдвоем|вдвоём|arkadaş|beraber|birlikte|znajom|kumpl|przyjaci|amis|avec (un|des) pote|entre pote|amigos|con amigos|联机|朋友|好友|一起|協力|友達|フレンド|친구|같이|přátel|kamarád|vänner|vrienden"
crash=r"crash|fatal error|black ?screen|won.?t (start|launch|load|open)|not (start|launch|load)ing|stuck (on|at|in) (the )?loading|loading (screen )?(stuck|forever|endless)|absturz|abstürz|stürzt|schwarze[rn]? bildschirm|schwarzbild|вылет|черный экран|чёрный экран|краш|зависа|не (запуска|загружа)|çök|siyah ekran|açılmıyor|donuyor|crashuje|czarny ekran|wywala|plante|écran noir|se cierra|pantalla negra|闪退|黑屏|崩溃|卡死|クラッシュ|落ちる|フリーズ|強制終了|튕|크래시|검은 화면|padá|spadne|krasch"
print('pos coop',c(pos,coop),'of',len(pos))
print('neg crash',c(neg,crash),'of',len(neg))
print('pos House Flipper',c(pos,r'house ?flipper'),' neg HF',c(neg,r'house ?flipper'))
print('neg DLC',c(neg,r'DLC|dlc|paid (pack|content)|paywall|дополнени|платн|扩展包|DLC'))
print('neg connect',c(neg,r'connection|disconnect|desync|lobby|host|invite|join|verbindung|соединени|подключ|bağlan|连接|掉线|联机'))
print('neg ai',c(neg,r'\bA\.?I\.?\b|AI[- ]|artificial intelligence|\bKI\b|\bИИ\b|нейросет|yapay zeka|AI生成|ＡＩ|\bIA\b'),' pos ai',c(pos,r'\bA\.?I\.?\b|AI[- ]|artificial intelligence|\bKI\b|\bИИ\b|нейросет|yapay zeka|AI生成|ＡＩ|\bIA\b'))
print('pos relax',c(pos,r'relax|chill|hours (fly|flew|flies)|addict|hooked|can.?t stop|entspann|расслаб|залип|затягив|rahatla|dinlendirici|odpręż|détend|relaj|解压|放松|癒|힐링|uklid'))
print('pos bug',c(pos,r'\bbugs?\b|glitch|broken|error|баг|błąd|bugi|BUG|hata'))
crash2=crash+r"|freez|froze|fatal|loading|blackscreen|lade(bildschirm|zeit)|загрузк|yükleme|wczytyw|chargement|加载|载入|ロード|로딩|načítání"
print('neg crash2',c(neg,crash2))
