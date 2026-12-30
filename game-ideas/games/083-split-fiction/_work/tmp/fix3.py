B='/home/user/gmwork/games/083-split-fiction/'
S={}
def r(f,a,b,n=1):
    if f not in S: S[f]=open(B+f,encoding='utf8').read()
    c=S[f].count(a)
    if c!=n: print('!!',f,c,a[:100]); return
    S[f]=S[f].replace(a,b)
r('01-gameplay.md',"| Family sharing? | the store lists it, and Remote Play Together as well; one player used family sharing until the pass was added to the same account, then only the trial opened (N269) | store, N269 |","| Family sharing? | the store lists it; one player used it until the pass was added to the same account, then only the trial opened (N269) | store, N269 |\n| Remote Play Together? | the store lists it (Steam's way to let a friend join a game for one sofa over the line: own knowledge, not checked); no player tells of it | store, 2026-12-25 |\n| Carry on on another machine? | on Steam yes: the progress goes into the cloud, for example from the PC to the Steam Deck and back | Steam news 2025-02-27; store |")
r('01-gameplay.md',"On Steam the progress goes into the cloud: save on the PC, carry on on the Steam Deck (Steam news 2025-02-27).","On Steam the progress goes into the cloud (section 12).")
r('01-gameplay.md',"rated 15 in Korea (P634°). Official age marks: not found","rated 15 in Korea (P634°); P418° has seen the labels Violence and Blood on the game's page at IGN. Official age marks: not found")
r('00-overview.md',"| Age rating | 15 in Korea (P634°); others not found","| Age rating | 15 in Korea (P634°); labels \"Violence\" and \"Blood\" seen by a player at IGN (P418°); others not found")
r('00-overview.md',"| Steam Deck | verified | Steam news 2025-02-27 |","| Steam Deck | verified; the progress travels between PC and Steam Deck through the Steam cloud | Steam news 2025-02-27 |\n| Also listed | Remote Play Together, Family Sharing | Steam, 2026-12-25 |")
r('08-what-players-liked.md',"good for \"about\", since a review that uses other words is missed):","the reviews not trusted, 12, section 1, are left out; good for \"about\", since a review that uses other words is missed):")
for f in ('images/index.md','_work/keep.txt'):
    r(f,"a small violet bow tie sits","a small round violet brooch at the neck sits")
for k,v in S.items(): open(B+k,'w',encoding='utf8').write(v)
