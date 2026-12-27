import json,sys,re
R={json.loads(l)['n']:json.loads(l) for l in open('/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl')}
for n in sys.argv[1:]:
    r=R[n];print('[%s %s %sh %s]'%(n,r['date'][:10],r.get('hours_then'),r['language']),re.sub(r'\s+',' ',r['text']),'\n')
