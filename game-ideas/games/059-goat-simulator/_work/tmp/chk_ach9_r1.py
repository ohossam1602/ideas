import re
man=open('02-content.md',encoding='utf-8').read()
s9=man[man.index('## 9. All 127'):man.index('## 10.')]
def norm(s): return ' '+re.sub(r'[^\w]+',' ',s.lower().replace('\u2019',"'")).strip()+' '
S=norm(s9)
wiki=open('_work/pages/goatsimulator-wiki-gg-wiki-achievement-9059f.txt',encoding='utf-8',errors='replace').read().splitlines()
base=[]
for l in wiki:
    if l.startswith('## Goat Simulator 3'): break
    if l.startswith('| | '):
        p=[x.strip() for x in l.split('|')]
        if len(p)>3 and p[2]!='Name': base.append(p[2])
add="""A new challenger has appeared|Big in Japan|Don't starve|Hang tight|Goat from above|Hoarder|I am goat|Look at it go!|Masterchef|Shattered dreams|Survivalist|Survive for your life|The Goa'th amendment|Too much fun|Warm bath|Zombie slayer
Bounce it!|Camel Cavalry|Dastardly|Fifty Shades of NPC|Goat Theft Auto|Goatfellas|Goatipede|Itsamee!|Le Voyage Dans la Lune.|Plentiful Masquerade|Retirement|Rocket League|Suppress the Suppressor|The Big Score|Cow Whisperer|The Song of my People|What's the Count?|You Raise Me Up!
Bacon Marauder|Be not afreight|Captain Industry|Fund this!|Gather $1000000|It's working... IT'S WORKING!|Miner Inconvenience|My little brony|NERD!|Ruler of the seven skies|Ready for the grill|Spend money to make money|splishy splashy wibbly wobbly timey wimey|Sweet Collection!|Testaholic|That's fedorable|The puke machine|The world is your canvas|Use the sword, goat|What came first? The alien or the egg?|Wow is that a limited edition?""".split('\n')
adds=[x for l in add for x in l.split('|')]
print('wiki names',len(base),'add-on names',len(adds))
def found(ns):
    return [n for n in ns if norm(n) in S]
fb=found(base); fa=found(adds)
print('named in section 9 from wiki list:',len(fb)); print(fb)
print('named in section 9 from add-ons:',len(fa), fa)
print('Retirement elsewhere:', 'retirement' in man.lower())
