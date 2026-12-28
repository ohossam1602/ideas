import json,re
D={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl'):
    d=json.loads(l); D[d['n']]=d
ids='N222 N399 N421 N670 N662 N734 N825 N856 N487 N438 N563 N845 N954 N902 N932 N757 N388 N139 P7 P34 P151 P186 P198 P248 P255 P295 P314 P345 P371 P442 P696 P717 P776 P868 P906 P944 P396 P864 P921 N905 P740 P995'.split()
o=[]
for i in ids:
    d=D[i]; o.append(f"[{i} {d['date'][:7]} {d['hours_then']}h {d['language']}] "+re.sub(r'\s+',' ',d['text'])[:3800])
k=len(o)//3
for j in range(3): 
    s='\n\n'.join(o[j*14:(j+1)*14]); open(f'/home/claude/gmwork/games/099-the-witness/_work/tmp/p{j+1}.txt','w').write(s); print(len(s))
