import json, glob, io, re, sys, os
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*storesearch*'))):
    s = io.open(p, encoding='utf-8').read()
    a = s.find('{'); b = s.rfind('}')
    try:
        d = json.loads(s[a:b+1])
    except Exception as e:
        print(p, 'ERR', e); continue
    print('##', os.path.basename(p)[40:90])
    for x in d['items'][:10]:
        pr = x.get('price') or {}
        print('  ', x['id'], x['name'], '|', (pr.get('initial') or 0)/100, '->', (pr.get('final') or 0)/100)
