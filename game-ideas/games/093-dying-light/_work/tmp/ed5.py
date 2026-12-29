import re,json,random
exec(open('/home/claude/gmwork/games/093-dying-light/_work/tmp/ed1.py').read().split("ed('00-overview.md'")[0])
r=open('/home/claude/gmwork/checks/093-1.md',encoding='utf-8').read()
a=re.search(r'errands and fetch quests: (N3,.*?N985)\.',r).group(1)
b=re.search(r'The 98 are these and (N16,.*?N986)\.',r).group(1)
A=a.split(', ');Bb=b.split(', ')
print(len(A),len(Bb),len(set(A)&set(Bb)))
ed('12-sources.md',[('N969, N979, N983, N985 |','N969, N979, N983, N985; repetition or boredom without errands: '+b+' |')])
