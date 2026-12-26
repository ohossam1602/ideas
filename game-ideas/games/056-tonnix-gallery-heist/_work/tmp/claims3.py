import sys,re,glob; sys.stdout.reconfigure(encoding='utf-8')
def pg(k):
    f=[x for x in glob.glob('pages/*') if k in x][0]; return re.sub(r'\s+',' ',open(f,encoding='utf-8').read())
C={
'kotaku-com-spy':['four|three|3 to|ten |twenty|dozen','fak|half|stop|abort|animation|tell','sound|hear|audio|audible|visual'],
'329070':['Hecker|Cimino','cocktail|party guests|party','mission|bug','single bullet|one shot|one bullet','Early Access'],
'1521580':['weapons','heat|thermal|infrared','ID|identi','camera','uniform|clothes|outfit','first-person'],
'1570330':['innocent','1-10|10 players|5v5','hint','random','interface','NewGen|Wandering','Released'],
'4285690':['JakeHub|Metater','Released','scanner|x-ray|dog','cavity|butt|strip'],
'3030560':['94%|69 user|Positive','three minutes|3 minutes','bar|percent|accura','grid|pin','Playful','Released'],
'820520':['Sweet Bandits|Tripwire','Released','hologra','briefcase|vault|package'],
'4024440':['Heister','trap','prank','14|autotroph'],
'327310':['skill|abilit','mouse','violen','Wonderstruck'],
'5061170':['Black Sea','SAT','shoot|gun'],
'4948000':['Black Sea','SAT','shoot|gun','players'],
'2355860':['window','barricade','farmer','4vs1|4v1'],
'rate-2647743':['mix|hold|which|swap|confus','sculpture|statue'],
'rate-4571893':['description|describe','line'],
'gorillasguild':['more like|Similar|like this','WILD HEIST|Sneak|Red-Handed|Coppers|Who Stole|Monaco|Next Door'],
'platforms-roblox':['Notoriety','bag','gallery'],
'945360':['mobile|phone|Android|iOS'],
}
for k,L in C.items():
    t=pg(k); print('=====',k)
    for r in L:
        m=list(re.finditer(r,t))
        print('  *',r,len(m),' || '.join(t[max(0,x.start()-70):x.end()+90] for x in m[:4]))
