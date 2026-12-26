import sys,re
sys.stdout.reconfigure(encoding='utf-8'); sys.stdin.reconfigure(encoding='utf-8',errors='replace')
L=[l.strip() for l in sys.stdin.read().split('\n')]
# cut the footer
for i,l in enumerate(L):
    if l.startswith('Per page:') or 'Topic Details' in l: L=L[:i]; break
skip={'View Profile View Posts','Report this post','< >','','Developer','Install Steam sign in |'}
out=[]
for i,l in enumerate(L):
    if l in skip or re.fullmatch(r'#\d+',l) or re.fullmatch(r'\d{1,2} \w{3}(, \d{4})? @ .*',l) and False: continue
    # a user name is the line before "View Profile"
    nxt=[x for x in L[i+1:i+4] if x][:1]
    if nxt and nxt[0].startswith('View Profile'): 
        out.append('--'); continue
    out.append(l)
t='\n'.join(out)
t=re.sub(r'\[?developer\]?\s*\n','[DEV] ',t)
print(t[:12000])
