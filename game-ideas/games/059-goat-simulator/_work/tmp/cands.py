import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
c = json.load(open('_work/cand.json', encoding='utf-8'))
d = {x['id']: x for x in c}
for i in sys.argv[1:]:
    x = d.get(i)
    if x:
        print(i, '%sx%s' % (x.get('w'), x.get('h')), x.get('page', '')[:90], '|', x.get('title', '')[:40], '| kept:', x.get('kept', ''))
