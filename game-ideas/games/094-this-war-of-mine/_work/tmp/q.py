import json,re
R={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); R[('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(r['n']))]=r
C={}
for l in open('codes.txt',encoding='utf8'):
    a=l.split()
    if a and a[0][0] in 'NP': C[a[0]]=a[1:]
kw={'REP':'repetit|boring|same|replay','SLOW':'slow|fast.?forward|wait|speed','COMB':'combat|fight|stealth','CTRL':'control|click|clunky','NOTUT':'tutorial|explain|tell you','ONE':'only one|one person|one survivor','BAG':'backpack|inventory|carry|slots','RNG':'random|RNG|luck','RAID':'raid|robbed|guard','HARD':'hard|difficult|unfair','EASY':'easy|too much|exploit','SAVE':'save','MOOD':'depress|sad|broken','SHALLOW':'shallow|depth|story|content','REAL':'realis','DEPR':'depress|fun','BUG':'bug|crash|black screen','DLC':'DLC','POL':'politic|Ukrain|Gaza','PRICE':'price|\\$','UI':'interface|text|font','AI':'AI','ANTI':'civilian|soldier|war','EMO':'cried|guilt|feel|moral','ATMO':'atmospher','ART':'art|visual|graphic|charcoal','MUS':'music|sound','SURV':'surviv|resource|manage','REPL':'replay|different','STORY':'story|stories','THINK':'think|choice|decision','ADD':'hours|addict','MOD':'workshop|mod|custom','CHAR':'character','CHEAP':'sale|cheap|worth'}
for c,rx in kw.items():
    side='N' if c in 'REP SLOW COMB CTRL NOTUT ONE BAG RNG RAID HARD EASY SAVE MOOD SHALLOW REAL DEPR BUG DLC POL PRICE UI AI'.split() else 'P'
    out=[]
    for k in C:
        if k[0]==side and c in C[k] and R[k]['language']=='english':
            t=re.sub(r'\s+',' ',R[k]['text'])
            for s in re.split(r'(?<=[.!?])\s+',t):
                if re.search(rx,s,re.I) and 25<len(s)<170: out.append((k,R[k]['date'][:4],s)); break
    print('##',c,len(out))
    step=max(1,len(out)//11)
    for o in out[::step][:12]: print('  ',*o)
