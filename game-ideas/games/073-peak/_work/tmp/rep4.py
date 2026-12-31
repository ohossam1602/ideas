import glob
B='/home/claude/gmwork/games/073-peak/'
def f(n,pairs):
    p=glob.glob(B+n)[0]; s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
f('07-*.md',[('"not made for humans" and hates most that you sprint by pressing the stick (translated).','"not made for humans" (translated) and hates most that you sprint by pressing the stick.')])
f('05-*.md',[('P849 loved seeing "the souls of several explorers" in the last update, and P864 names an "island of ghosts" (translated);','P864 names an island of ghosts in the last update, and what P849 loved there is "the souls of several explorers";')])
f('09-*.md',[('no patch note speaks of the storm\'s strength or its pauses.','no saved patch note speaks of the storm\'s strength or its pauses (some long notes were cut by the collector).')])
