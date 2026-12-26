p='../02-content.md'
s=open(p,encoding='utf-8').read()
a=s.index('## Achievements'); b=s.index('## Hidden collectibles')
ach=open('tmp/ach-section.md',encoding='utf-8').read()
col=open('tmp/collect.md',encoding='utf-8').read()
s=s[:a]+ach+"\n"+col
open(p,'w',encoding='utf-8',newline='\n').write(s)
