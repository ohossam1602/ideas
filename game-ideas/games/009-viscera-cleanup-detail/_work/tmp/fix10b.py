p='../10-similar-games.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('put things back in their old places, set the traps again, fill the chests, feed the monsters. Helpers are living creatures, for example a chest that eats rubbish. Dead friends make new mess, a fine circle.',
  'put things back in their original places, set the traps again, refill the chests and keep the monsters fed, or they eat you or your friends. The helpers are creatures of the place: a slime mop and a mimic help with the blood.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
