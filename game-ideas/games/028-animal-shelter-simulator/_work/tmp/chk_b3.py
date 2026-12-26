exec(open('chk_snip.py',encoding='utf-8').read().split("show('N60'")[0].split("def show")[0])
def show(n,pat,w=170,k=2,ans=False):
    t=rv[n]['text']; c=0
    for m in re.finditer(pat,t,re.I):
        print('==',n,'..',t[max(0,m.start()-w):m.end()+w].replace('\n',' ')); c+=1
        if c>=k: break
    if not c: print('==',n,'NO MATCH', len(t))
show('P283',r'分钟|分鐘|minute')
show('P37',r'patch|update|Tag|Stunden|Patch',120)
show('P249',r'aggress|minute|heart')
show('P55',r'aggressive|打架|fight')
show('N240',r'25|inspect')
show('N455',r'decline|filter|sort')
show('P942',r'parc|promena|passeggiat|parco|fame',150,2)
show('N435',r'bâtiment|déplac|bouger',150,2)
show('N424',r'picture|photo|float',150,2)
show('P697',r'build|lost|taken',150,2)
show('N475',r'breed|age|gender|sex',130,2)
show('P184',r'значк|символ|подпис|надпис|слов|икон',150,3)
for n in ['N506','N509','N408']:
    a=rv[n].get('developer_answer') or rv[n].get('answer') or ''
    print('== ANSWER',n,':',a[:400].replace('\n',' '))
print(list(rv['N506'].keys()))
