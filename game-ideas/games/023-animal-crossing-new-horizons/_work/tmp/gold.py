import sys; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
for x in load('recipes-json'):
    if x.get('name','').startswith('golden') and x.get('name') in ('golden axe','golden rod','golden net','golden shovel','golden slingshot','golden watering can','golden ladder set-up kit','golden wand'):
        print(x['name'], x.get('materials'), x.get('source'), x.get('sourceNotes'))
