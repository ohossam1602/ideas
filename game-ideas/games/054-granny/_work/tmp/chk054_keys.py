src=open("D:/Omar Games/games/054-granny/_work/tmp/chk054_chain.py",encoding="utf-8").read().split("def req")[0]
src=src.replace('CRANK_CUPBOARDS = sys.argv[1]=="bars"','CRANK_CUPBOARDS=False')
exec(src)
for n in sorted(P):
    print(n,len(P[n]),"chain cutter" in P[n],"wooden stick" in P[n])
