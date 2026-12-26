import itertools
def subsets(base, ups):
    for r in range(len(ups)+1):
        for c in itertools.combinations(ups, r):
            yield base+sum(v for _,v in c), [n for n,_ in c]
cor=list(subsets(250,[("walls",350),("music",350),("net",425),("solar",425),("coll",500),("feed",500)]))
gar=list(subsets(250,[("soil",350),("spr",500),("scare",425),("mix",500),("dlx",650)]))
sil=[450,950,1525,2175]; inc=[450,950]
full_c=max(cor)[0]; full_g=250+350+500+425; full_s=2175; full_i=950
print("all upgrades w/o Ogden:", 11*full_c+11*full_g+3*full_s+full_i)
print("all upgrades with Ogden:", 11*full_c+11*(full_g+1150)+3*full_s+full_i)
hits=[]
for (c,cn),(g,gn),s,i in itertools.product(cor,gar,sil,inc):
    t=11*c+11*g+3*s+i
    if 45650<=t<45750: hits.append((t,cn,gn,s,i))
print(len(hits))
for h in hits[:8]: print(h)
