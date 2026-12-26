import sys; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
for k in ['fish-json','insects-json','sea-20creatures-json','fossils-json','artwork-json','gyroids-json','villagers-json','tools-goods-json','recipes-json','music-json','other-json','construction-json','special-20npcs-json','seasons-20and-20events-0af72'.replace('-0af72',''),'paradise-20planning-jso','message-20cards-json']:
    try:
        d=load(k)
    except Exception as e:
        print(k,'ERR',e); continue
    x=d[0]
    print(k,len(d),sorted(x.keys())[:40])
