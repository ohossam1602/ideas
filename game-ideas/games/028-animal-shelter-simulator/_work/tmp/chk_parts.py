import re,sys
sys.stdout.reconfigure(encoding='utf-8')
for f in ['08-what-players-liked.md','09-what-players-disliked.md']:
    t=open(f,encoding='utf-8').read()
    parts=re.split(r'(?m)^(?=#{2,3} )',t)
    for p in parts:
        h=p.split('\n')[0]
        if not h.startswith('### '): continue
        labs=re.findall(r'\*\*([^*]{2,40}?):\*\*',p)
        miss=[]
        for name,pat in [('what',r'What'),('how often',r'How often'),('reason',r'Why|Reason'),('quote',r'Quote'),('new game',r'new game')]:
            if not any(re.search(pat,l,re.I) for l in labs): miss.append(name)
        q=len([1 for m in re.finditer(r'\((?:[PN]\d+)[^)]*\)',p)])
        if miss: print(f[:2],h,'| missing:',miss,'| review numbers cited:',q)
