# usage: ids.py WIDTH ID [ID ...] : prints whole reviews by number (cut to WIDTH characters)
import json,io,sys
sys.stdout.reconfigure(encoding='utf-8')
w=int(sys.argv[1])
want=set(sys.argv[2:])
for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n'] in want:
        t=r['text'].replace('\n',' / ')
        print(r['n'],'h',r['helpful'],'t',r['hours_then'],r['language'][:3],r['date'],'ref' if r['refunded'] else '','|',t[:w],'...' if len(t)>w else '')
