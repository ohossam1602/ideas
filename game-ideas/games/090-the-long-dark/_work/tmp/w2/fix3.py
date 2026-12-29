G='/home/claude/run/game-ideas/games/090-the-long-dark/'
def rep(f,prs):
    s=open(G+f).read()
    for a,b in prs:
        n=s.count(a)
        if n!=1: print('!!',f,n,a[:70]); continue
        s=s.replace(a,b)
    open(G+f,'w').write(s)
rep('10-similar-games.md',[("N388 praises its amount of content,","N388 names it, with a mod that adds content, for those who want much to do,")])
rep('04-art-and-look.md',[("| First home | `011`, `012`; `013`, `015` (guess) |","| First home | `011`, `012`; `013` (guess) |"),
("| `001` to `010` |","| `001` to `004`, `006`, `009`, `010`; `005`, `007` (guess); `008` shows such a hamlet (region not known) |")])
s=open(G+'_work/handover.md').read(); s=s.replace("\nUNFINISHED: last whole read.\n",""); open(G+'_work/handover.md','w').write(s.rstrip()+'\n')
