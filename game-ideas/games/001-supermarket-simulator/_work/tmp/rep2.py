import io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
G='D:/Omar Games/games/001-supermarket-simulator/'
E={'01-gameplay.md':[('This is the greatest gap of the game (09-11).','In our judgement this is the greatest gap of the game (09-11).')],
'03-progression-and-economy.md':[('**The first ten hours** are praised nearly without exception;','**The first ten hours** are often praised, also by players who later give up;')],
'04-art-and-look.md':[('that is the main reason for the "cheap" impression','that is one reason for the "cheap" impression'),('| the most satisfying movement of the game |','| a very satisfying movement (our judgement) |')],
'07-controls-and-interface.md':[('It is the most important control idea of the game.','We judge it the most important control idea of the game.'),('It joins two walks into one and is the most loved comfort tool.','It joins two walks into one, and players praise it among the comfort tools (08-11).'),('**Small print** was the greatest interface fault:','**Small print** was a common interface complaint (09-14):')],
'11-how-ours-could-be-better.md':[('the most requested comfort of the original (P750, N810).','a comfort players of the original ask for (N636, N810, P750).')]}
bad=0; out={}
for f,l in E.items():
    t=open(G+f,encoding='utf-8',newline='').read()
    for old,new in l:
        c=t.count(old)
        if c!=1: print('PROBLEM',f,c,old[:80]); bad+=1; continue
        t=t.replace(old,new)
    out[f]=t
if not bad:
    for f,t in out.items(): open(G+f,'w',encoding='utf-8',newline='').write(t)
    print('written',len(out))
