exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"(too much|extra|wrong) (change|money)|change.{0,40}(back|too much)|(gave|give|given|giving).{0,20}too much|zu viel (wechsel|rückgeld)|wechselgeld|сдач.{0,40}(обратно|вернуть|назад|лишн)|(лишн).{0,30}сдач|找(多|错)|釣り銭|お釣り.{0,20}(多|戻)|거스름돈|troco.{0,40}(a mais|errado|demais)|(rendu|monnaie).{0,30}(trop|arrière)|para üstü.{0,30}(fazla|geri)|cambio.{0,30}(de más|demás|devolver)"
for r in R:
    if re.search(rx,r['text'],re.I):
        t=r['text'].replace('\n',' '); m=re.search(rx,t,re.I); print(r['n'],r['date'],'|',t[max(0,m.start()-70):m.end()+110])
