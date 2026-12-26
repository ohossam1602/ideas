# usage: show.py N12 P48 ... : prints full reviews
import sys,json,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
want=set(sys.argv[1:])
for l in open('D:/Omar Games/games/034-food-truck-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n'] in want:
        print('###',r['n'],r['date'],r['language'],'hours',r['hours_then'],'/',r['hours_total'],'helpful',r['helpful'],'refunded',r['refunded'])
        print(r['text']); 
        if r.get('developer_answer'): print('   DEV:',r['developer_answer'][:700])
        print()
