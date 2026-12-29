import json,sys,re
R={}
for l in open('/home/claude/gmwork/games/094-this-war-of-mine/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); 
    R[d.get('n')]=d
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='keys': print(list(R.items())[0])
    elif a[0]=='len':
        for n in a[1:]: print(n,len(R[n]['text'] if 'text' in R[n] else str(R[n])))
    else:
        for n in a: 
            d=R[n]; print('=====',n,d.get('date') or d.get('created'),d.get('lang'),'\n',d.get('text') or d)
