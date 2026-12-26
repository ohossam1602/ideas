import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
def show(n,pat,w=220,k=3):
    t=rv[n]['text']; c=0
    print('==',n,len(t))
    for m in re.finditer(pat,t,re.I):
        print('   ..',t[max(0,m.start()-w):m.end()+w].replace('\n',' ')); c+=1
        if c>=k: break
    if not c: print('   NO MATCH')
pass
pass
pass
pass
pass
print('----- batch 2')
show('N483',r'микроскоп|microscop|10|девят',200,4)
show('N389',r'harsh|contrast|bright|dark|white',200,3)
show('P309',r'50|inventory',150,3)
show('P182',r'52|padesát',150,3)
show('N28',r'植物|树|fountain|tree|plant|kerb',150,3)
for n in ['P359','P399','P401','P449']:
    show(n,r'nintendo|dogs|pet ?vet|childhood|DS|Dogz|Petz|童年|小时候',120,2)
