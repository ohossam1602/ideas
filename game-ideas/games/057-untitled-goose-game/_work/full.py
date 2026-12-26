import sys,json,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8")
want=set(sys.argv[2:])
for line in open(sys.argv[1],encoding='utf-8'):
    d=json.loads(line)
    if d['n'] in want: print('##',d['n'],d['date'],d['hours_then'],'h',d['language'],'help',d['helpful'],'\n'+d['text'][:3500]+'\n')
