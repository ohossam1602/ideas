p=r'D:\Omar Games\games\052-hello-neighbor\_work\notes.md'
t=open(p,encoding='utf-8').read()
old=t[t.index('## State (update after each step)'):t.index('## Facts with source')]
new='''## State (update after each step)
- [x] Brief and instructions read
- [x] Sources collected (174 pages in _work/pages)
- [x] Reviews read (all 16 portions, 2,089 reviews)
- [x] Pictures chosen (100 in images/, index.md complete, all 62 contact sheets seen)
- [ ] Files written: none yet (second teammate, 2026-12-25: writing 00 to 12 one after the other now)

'''
t=t.replace(old,new)
open(p,'w',encoding='utf-8',newline='\n').write(t); print('state ok')
