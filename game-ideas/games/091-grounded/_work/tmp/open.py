import re,glob
for f in sorted(glob.glob('/home/user/gmwork/games/091-grounded/[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\bguess|°|not (found|named|proven|said|given)\b|unknown',l):
            if '° =' in l[m.start()-2:m.start()+4]: continue
            print(f.split('/')[-1][:2],i,'|',l[max(0,m.start()-75):m.end()+25].replace('\n',''))
