import sys; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load
o=load('other-json')
want=['apple','orange','pear','peach','cherry','coconut','wood','softwood','hardwood','stone','iron nugget','gold nugget','clay','clump of weeds','star fragment','99,000 Bells','wasp nest','bamboo piece','Nook Miles Ticket','pearl','pumpkin','wheat']
for x in o:
    if x.get('name') in want:
        v=x.get('variations') or [x]
        print(x['name'], 'sell', x.get('sell', v[0].get('sell')), 'stack', x.get('stackSize', v[0].get('stackSize')))
