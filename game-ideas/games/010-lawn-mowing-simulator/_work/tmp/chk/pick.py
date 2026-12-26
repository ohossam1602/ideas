import re,random,json
out=[]
for f in ('../08-what-players-liked.md','../09-what-players-disliked.md'):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        if not line.startswith('- ') and not line.startswith('| '): continue
        if re.search(r'\((?:[^()]*?(?:19|20)\d\d[^()]*)\)',line) and '"' in line:
            out.append((f[3:5],i,line.strip()))
random.seed()
print(len(out))
for x in random.sample(out,6): print(x[0],x[1],x[2])
