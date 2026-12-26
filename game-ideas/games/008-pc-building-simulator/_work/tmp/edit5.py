import glob
def load(n):
    p=glob.glob(n+'-*.md')[0]; return p, open(p,encoding='utf-8',newline='').read()
def save(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
p,t=load('05')
t=rep(t,'The last story comes at level 20 with a special mail (P684).','''The last story comes at level 20 with a special mail (P684).

**The first day** (4 January 2021 in the game; level 1, 1,000 $, `094-it-expansion-welcome-mail.jpg`): the founder's welcome mail says that "due to previous incidents" all printing has been moved into your workshop, so keep the printer working, and: "Do NOT attempt to leave the workshop via the windows." It ends with three joke awards, one of them for "Best Places to Work" from "TechFarce". Tim writes "Good luck!"; the colleagues Natalia Graves ("Fresh meat") and Matt Wilkem ("Let's get you onboarded!!!") write too.''')
i=t.index('From "gaiaworld".'); j=t.index('\n',i)
t=t[:j]+' Her instructions, read in the Russian version (`098-healer-mail-with-repair-rites.jpg`): coat the processor with thinned thermal paste, burn the thigh bone of a sheep before the computer (a chicken leg will do), tape a round magnet to your forehead and your chest, and keep away from the PC during the rites.'+t[j:]
save(p,t)
p,t=load('02')
t=rep(t,'**Rewards:** a present of each player for the room, a gold watch for each team, farewell letters.','**Rewards:** a present of each player for the room, a gold watch for each team, farewell letters. A full shelf (`095-esports-shelf-of-player-gifts.jpg`) holds the three watches and small gifts such as a puzzle cube, a horned helmet, a brain in a jar, a penguin and toy figures; the player who posted it counts 26 gifts.')
t=rep(t,"Up to five \"Kudos\" instead of stars (Steam news 2021-12-14).","Up to five \"Kudos\" instead of stars (Steam news 2021-12-14). The corner display shows an XP bar, the level, a face for the mood and money; the first day is 4 January 2021 with 1,000 $ (`094-it-expansion-welcome-mail.jpg`). Work rooms include a loft with a blue slide (`058`) and an open-plan office with standing desks, exercise balls and a wall of coloured part shapes (`099-irratech-open-plan-with-tool-wall.jpg`).")
save(p,t)
print('ok')
