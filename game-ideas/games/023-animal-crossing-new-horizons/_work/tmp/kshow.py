import json,sys,re
r=json.load(open(r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\reviews\kakaku.json',encoding='utf-8'))
items=sorted(r.items(),key=lambda kv: kv[1]['date'],reverse=True)
a,b,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for k,(rid,v) in enumerate(items[a:b],a+1):
    t=re.sub(r'\s+',' ',v['text'])
    t=re.sub(r'【(操作性|グラフィック|サウンド|熱中度|継続性|ゲームバランス|総評)】',lambda m:'['+m.group(1)[0]+']',t)
    print('K%d %s*%s %s'%(k,v['sc'].get('満足度'),v['date'][2:7],t[:n]))
