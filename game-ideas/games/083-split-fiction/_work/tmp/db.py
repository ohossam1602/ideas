import re,glob,json
R={}
base='/home/user/gmwork/games/083-split-fiction/_work/reviews/'
for f in sorted(glob.glob(base+'*.txt')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'^\[([NP]\d+) \| ([^\]]*)\] ?(.*)$',l.rstrip('\n'))
        if m: R[m.group(1)]=[m.group(2),re.sub(r'\[\+\d+ characters\]$','',m.group(3)).strip()]
for f in sorted(glob.glob('/home/user/gmwork/rest/083/*.txt')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'^\[([NP]\d+) \| ([^\]]*)\] ?(.*)$',l.rstrip('\n'))
        if m:
            t=m.group(3); t=re.sub(r'^\.\.\. ?','',t)
            if m.group(1) in R: R[m.group(1)][1]+=t
            else: R[m.group(1)]=[m.group(2),t]
json.dump(R,open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json','w'),ensure_ascii=False)
print(len(R), sum(k[0]=='N' for k in R), sum(k[0]=='P' for k in R))
