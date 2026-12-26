import sys; sys.stdout.reconfigure(encoding="utf-8")
import re,glob
P='pages/'
def pg(k):
    f=[x for x in glob.glob(P+'*') if k in x][0]; return re.sub(r'\s+',' ',open(f,encoding='utf-8').read())
C={
'945360':['\\$','English Reviews|All Reviews','Reviews:'],
'en-wikipedia':['4 to 15|four to fifteen|4–15|15 players','three impostors|up to three','emergency meeting','ghost'],
'4024440':['\\$','3-8|3 to 8|eight','procedural|generated|new layout|different','voice','Mac','English and','Cloud','All Reviews|English Reviews','174'],
'327310':['\\$','25','three|3 ','Metacritic|metascore','tense','alarm','132'],
'5061170':['\\$','53','record','2-8|8 players','hunter'],
'4948000':['\\$','228','87%','flies|fly','microphone'],
'5538620':['474','Free','Released','pigeon'],
'2355860':['\\$','101','solo','barricade|trap','Released'],
'blackcoffeepanda':['16','2024','gadget','forge|forger','Godot'],
'rate-2647743':['museum slowly','slowly fill','two forger|mixed|wrong','score|likeness','of one'],
'rate-4571893':['201','winner|1st|#1|rank','wanted','line.?up','five|team|made by'],
'3255890':['70','87%|272','African','Nyamakop|Released'],
'582550':['wine','87%|2,619','2017','judge|custom'],
'steamspy':['average','median','owners'],
'steamranker':['peak','925','855','565','40,233','7,760'],
'markan':['5,177','11,503','27,493','net','553','followers','wishlist','661','Cloud'],
'gorillasguild':['hour','playtime','165|170','Snapped'],
}
for k,L in C.items():
    t=pg(k); print('=====',k,len(t))
    for r in L:
        m=[x for x in re.finditer(r,t,re.I)]
        print('  *',r,len(m), ' || '.join(t[max(0,x.start()-60):x.end()+80] for x in m[:2]))
