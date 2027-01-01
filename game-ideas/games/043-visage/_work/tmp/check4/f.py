import random
exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
random.seed(11)
h=hits('n-bore',3,45,45); s=sorted(random.sample(h,110),key=lambda x:int(x[0]))
for n,w in s: print(n,w[:300])
