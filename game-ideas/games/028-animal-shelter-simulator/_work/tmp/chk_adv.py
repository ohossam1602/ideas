import re,json,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
print('--- developer answers: achievements+settings')
for d in rv:
    a=d.get('developer_answer') or ''
    if re.search(r'achievement',a,re.I) and re.search(r'setting|difficult|modif|easy|easier',a,re.I):
        print(d['n'],d['date'],a[:300].replace('\n',' '))
print('--- developer answers: closing / game over')
for d in rv:
    a=d.get('developer_answer') or ''
    if re.search(r'bankrupt|game over|shelter (will |gets |is )?clos|lose (your|the) (save|shelter)|(reputation|money).{0,80}(reputation|money).{0,60}(zero|low|negative|drop)',a,re.I):
        print(d['n'],d['date'],a[:400].replace('\n',' '))
print('--- guides')
for f in glob.glob('pages/steamcommunity-com-sharedfiles-filedetails-id-*.txt'):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        if re.search(r'setting|difficult|modif|game over|bankrupt|shelter (closes|will close)|lose the game|Start small|50 animals|fifty',l,re.I):
            print(f[-28:],i,l.strip()[:260])
