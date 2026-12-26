# exact-string replacer: rep.py target.md pairs.txt
# pairs.txt: blocks "<<<OLD\n...\n===NEW\n...\n>>>"; every OLD must occur exactly once
import sys,re
target,pairs=sys.argv[1],sys.argv[2]
s=open(target,encoding='utf-8').read()
p=open(pairs,encoding='utf-8').read()
blocks=re.findall(r'<<<OLD\n(.*?)\n===NEW\n(.*?)\n>>>',p,re.S)
bad=[o for o,n in blocks if s.count(o)!=1]
if bad:
    for o in bad: print('NOT EXACTLY ONCE (%d): %s'%(s.count(o),o[:90]))
    sys.exit(1)
for o,n in blocks: s=s.replace(o,n)
open(target,'w',encoding='utf-8',newline='\n').write(s)
print('replaced',len(blocks))
