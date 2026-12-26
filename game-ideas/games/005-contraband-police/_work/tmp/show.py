import json,sys
want=set(sys.argv[2].split(','))
for l in open(sys.argv[1],encoding='utf8'):
    r=json.loads(l)
    k=('N' if str(r['kind']).lower().startswith('n') else 'P')+str(r['n'])
    if k in want or str(r['n']) in want:
        print(k,r['date'],r['hours_then'],r['language'],r['helpful'],'|',r['text'][:int(sys.argv[3])].replace('\n',' / '));print('--')
