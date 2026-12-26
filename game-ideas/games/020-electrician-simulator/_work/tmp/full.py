import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/020-electrician-simulator/_work/'
want=sys.argv[1].split(',')
mx=int(sys.argv[2]) if len(sys.argv)>2 else 3000
d={}
for l in open(base+'reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
for w in want:
    r=d.get(w)
    if not r: print('==',w,'not there'); continue
    print('==',w,r['language'],r['date'],'h',r['helpful'],'hours',r['hours_then'],'/',r['hours_total'],'|',(r['text'] or '')[:mx].replace('\n',' '))
    if r.get('developer_answer'): print('   ANSWER:',str(r['developer_answer'])[:700].replace('\n',' '))
