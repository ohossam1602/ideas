import re,json,io,os,sys
R='D:/Omar Games/games/001-supermarket-simulator/'
ids={json.loads(l)['n'] for l in open(R+'_work/reviews/raw.jsonl',encoding='utf-8')}
for f in sorted(os.listdir(R)):
    if f.endswith('.md'):
        bad=sorted({c for c in re.findall(r'\b([NP]\d{1,4})\b',open(R+f,encoding='utf-8').read()) if c not in ids})
        if bad: print(f,bad)
print('done')
