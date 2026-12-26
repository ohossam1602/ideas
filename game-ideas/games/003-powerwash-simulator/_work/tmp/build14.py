import json,re
root='D:/Omar Games/games/003-powerwash-simulator/'
packs=json.load(open('wiki-packs.json',encoding='utf-8'))
eq=json.load(open('wiki-equip.json',encoding='utf-8'))
def aids(a):
    if a in ('N/A',''): return 'none'
    out=[]
    for p in a.split(','):
        m=re.match(r'\s*(.*?)\s*x\s*(\d+)\s*$',p)
        k=m.group(1).lower(); n=m.group(2)
        k={'step stool':'stool','step stools':'stool','ladder':'ladder','ladders':'ladder','scaffolding':'scaffold'}[k]
        out.append('%s %s'%(k,n))
    return ', '.join(out)
def soap(e):
    nl=e.get('Nozzles and Cleaning Liquids','')
    nl=re.sub(r'^.*?Nozzle(?= [A-Z][a-z]+(?:-Purpose)? Cleaner)\s*','',nl) if 'Cleaner' in nl else ''
    items=re.findall(r'(Glass|Metal|Wood|Stone|Rock|Multi-Purpose) Cleaner (Infinite|[\d.]+)\s*L',nl)
    if not items: return 'none'
    if all(v=='Infinite' for _,v in items): return ', '.join(k.lower() for k,_ in items)+': unlimited'
    return ', '.join('%s %s'%(k.lower(),('%g'%float(v))) for k,v in items)
W={'Prime Vista PRO':'PRO','Prime Vista 1500':'PV1500','Prime Vista 3000':'PV3000','Urban X U2':'Urban X','Muxcalibur':'Muxcalibur','Jetwash 5000':'Jetwash 5000'}
# bonus and seasonal rows
s=open(root+'02-content.md',encoding='utf-8').read()
start=s.index('| Mars Rover | 43 (20)')
end=s.index('A career job has on average')
rows=[l for l in s[start:end].split('\n') if l.startswith('|')]
new=['','| Bonus or seasonal job | Parts (kinds) | Largest groups | Dirt kinds | Climbing aids | Washer; soap given (litres) |','|---|---|---|---|---|---|']
key={'Mars Rover':'Clean The Mars Rover','Steam Locomotive':'Clean The Steam Locomotive','Gnome Fountain':'Clean The Gnome Fountain','Mini Golf Course':'Clean The Mini Golf Course','Satellite Dish':'Clean The Satellite Dish','Solar Station':'Clean The Solar Station','Food Truck':'Clean The Food Truck','Paintball Arena':'Clean The Paintball Arena','Excavator':'Clean The Excavator','Spanish Villa':'Clean The Spanish Villa',"Santa's Workshop":"Clean Santa's Workshop",'Cruise Ship Sun Deck':'Clean The Cruise Ship Sun Deck'}
for r in rows:
    c=[x.strip() for x in r.strip('|').split('|')]
    e=eq[key[c[0]]]
    c[4]=aids(e.get('Access',''))
    c.append('%s; %s'%(W[e['Power Washer']],soap(e)))
    new.append('| '+' | '.join(c)+' |')
assert len(rows)==12, len(rows)
s=s[:start].rstrip('\n')+'\n'+'\n'.join(new)+'\n\n'+s[end:]
# pack table
old_start=s.index('**Pack jobs.** Pay')
lines=['**Pack jobs.** Pay is what the job\'s wiki page states; no bonus is listed (my conclusion: packs give none). The washer of each pack is named beside it where the wiki states it; every pack with a stated washer also gives all three extensions. "-" means that the wiki\'s part table is empty.','',
'| Pack job | Client, pay | Parts (kinds) | Largest groups | Dirt kinds | Climbing aids | Soap given (litres) |','|---|---|---|---|---|---|---|']
table=s[old_start:].split('\n')
oldrows={}
for l in table:
    if l.startswith('| ') and not l.startswith('| **') and not l.startswith('| Pack job'):
        c=[x.strip() for x in l.strip('|').split('|')]
        oldrows[c[0]]=c
pack=None
for x in packs:
    if x['pack']!=pack:
        pack=x['pack']
        e=eq.get(x['name'])
        head='**%s**'%pack + (' (washer: %s)'%W[e['Power Washer']] if e else '')
        lines.append('| %s | | | | | | |'%head)
    c=oldrows[x['name']]
    e=eq.get(x['name'])
    c=c+([aids(e.get('Access','')),soap(e)] if e else ['not stated','not stated'])
    lines.append('| '+' | '.join(c)+' |')
assert len(oldrows)==41, len(oldrows)
s=s[:old_start]+'\n'.join(lines)+'\n'
assert all(ord(ch)<128 for ch in '\n'.join(lines+new))
open(root+'02-content.md','w',encoding='utf-8',newline='\n').write(s)
print('ok')
