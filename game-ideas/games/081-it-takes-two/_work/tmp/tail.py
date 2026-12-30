import json,sys,re,glob
lo,hi,kind,minc=int(sys.argv[2]),int(sys.argv[3]),sys.argv[1],int(sys.argv[4])
langs=sys.argv[5].split(',') if len(sys.argv)>5 else None
rows={}
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
for f in sorted(glob.glob('/home/user/gmwork/games/081-it-takes-two/_work/reviews/%s-0*.txt'%('negative' if kind=='N' else 'positive'))):
    for line in open(f,encoding='utf-8'):
        m=re.match(r'\[([NP])(\d+) \|',line); c=re.search(r'\[\+(\d+) characters\]\s*$',line)
        if m and c and lo<=int(m.group(2))<=hi and int(c.group(1))>=minc:
            r=rows[m.group(1)+m.group(2)]
            if langs and r['language'] not in langs: continue
            t=re.sub(r'\s+',' ',r['text']).strip()
            n=int(c.group(1)); print('[%s%s %s] …%s\n'%(m.group(1),m.group(2),r['language'],t[-(n+15):][:3500]))
