import sys,re; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
e=load('seasons-20and-20events-0af72'[:-6])
def clean(s): return re.sub(r'[^\x20-\x7e]+','-',str(s))
for x in e:
    if x['type'] in ('Special event','Basegame event','Shopping season','Crafting season'):
        print(x['type'][:5],'|',x['name'],'|',clean(x['datesNorthernHemisphere'])[:60],'|',x.get('versionAdded'))
