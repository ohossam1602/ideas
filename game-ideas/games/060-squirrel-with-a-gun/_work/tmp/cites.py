import json,re,sys
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=r.get('text','').replace('\n',' ')
def show(i,keys,w=90):
    t=R.get(i,'(missing)')
    m=re.search(keys,t,re.I) if keys else None
    if m: print(i,'|',t[max(0,m.start()-w):m.end()+w])
    else: print(i,'| NOMATCH |',t[:2*w+40])
for spec in [
 ("N402","sprint|run|dodge|slid"),("N301","走|ダッシュ|回避|dodge|run|slow"),("P41","death|die|acorn|checkpoint"),("P510","reload|vehicle|car"),
 ("N71","nuts|seconds|death"),("N592","nuts|second|death"),("P61","黄色|サークル|消費"),("N466","10秒|秒|处决"),("N40","shot|cut ?scene|scene"),
 ("N457","SMG|jump|finisher|boat"),("N473","bush|hide"),("N490","hair|same"),("P864","trash|rubbish|garbage|monster|쓰레기|垃圾|ゴミ|мусор"),("N546","miss|aim"),
 ("P153","patt|four|4 |way"),("N58","throw"),("N122","save"),("P53","hint|explan|button|hour"),("N71","difficult|easy|mode"),
 ("P144","div|water|swim|suit"),("N145","坚果|金|不"),("P622","reload|save|respawn|acorn"),("P525","gambl|tune|melody|instrument"),("P874","lumen|light|off"),
 ("P185","light|white|exposure"),("P702","T-pos|spread|freeze|arm"),("P33","asset|store"),("N405","cut ?scene|laugh|hour"),("N588","skip|cut"),("P223","skip|cut"),
]:
    show(spec[0],spec[1])
