import json,sys,re
R={}
for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
print('answers:',[ (k,r['developer_answer'][:200]) for k,r in R.items() if r['developer_answer']][:20])
off=int(sys.argv[1])
for k in sys.argv[2:]:
    t=re.sub(r'\s+',' ',R[k]['text']); print('['+k+']',len(t),t[off:],'\n')
