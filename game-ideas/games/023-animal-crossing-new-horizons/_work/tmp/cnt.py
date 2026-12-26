import sys,os,glob,json; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
keys=['accessories-json','bags-json','bottoms-json','ceiling-20decor-json','clothing-20other-json','construction-json','dress-up-json','fencing-json','floors-json','headwear-json','interior-20structures-j','message-20cards-json','miscellaneous-json','photos-json','posters-json','reactions-json','rugs-json','shoes-json','socks-json','tops-json','umbrellas-json','wall-mounted-json','wallpaper-json','other-json','paradise-20planning-jso','tools-goods-json']
for k in keys:
    try:
        d=load(k)
    except Exception as e:
        print(k,'ERR',str(e)[:80]); continue
    names=len(set(x.get('name') for x in d))
    var=sum(len(x.get('variations') or []) or 1 for x in d)
    print(k,len(d),names,var)
