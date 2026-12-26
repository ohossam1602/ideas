import sys; sys.stdout.reconfigure(encoding="utf-8")
import re,glob,os
P='pages/'
def pg(k):
    f=[x for x in glob.glob(P+'*') if k in x][0]; return re.sub(r'\s+',' ',open(f,encoding='utf-8').read())
C={
'4704690':['2-10','2 ~ 10','recommended','public matches','Workshop','\\$','players'],
'pcgamer-com-games-sports':['82','satisfying ritual','desync','collision','quick match','ping','moderation','interface| UI '],
'schellgames':['two months','two people|two-person|two developers','whistle'],
'80-lv':['15 million','3 million|three million','26 days','10 million'],
'329070':['Sexual','seduc','minutes','replay','spectat','\\$','English Reviews'],
'kotaku-com-spy':['learning curve','minutes','games in a row|matches|10|20','halfway|half-way|interrupt|cancel|bluff','seduc'],
'1521580':['32','20\\+|twenty','level editor','5 maps|five|maps','third.person','4 GB','Linux|SteamOS','\\$'],
'1570330':['always ready','Prop Hunt','maps','notoriety','4 GB','English Reviews|All Reviews','bribe','\\$'],
'4285690':['voice control','bark','maps','2 GB','lobb','\\$','All Reviews|English Reviews','hijack','parrot'],
'3030560':['abstracted','Friend Pass','three friends|3 friends','undo','fill','Tiny Brush','time-lapse|timelapse','leaderboard','\\$','seven|up to 7|8 players'],
'820520':['\\$','English Reviews','squad|trio','agents'],
'pcgamer-com-deceive':['miserable','proximity','quibble','82','four maps|4 maps','eight'],
}
for k,L in C.items():
    t=pg(k); print('=====',k,len(t))
    for r in L:
        m=[x for x in re.finditer(r,t,re.I)]
        print('  *',r,len(m), ' || '.join(t[max(0,x.start()-70):x.end()+90] for x in m[:3]))
