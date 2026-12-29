import sys; sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
rows=[]
for l in open('/home/user/gmwork/checks/091-1.md',encoding='utf8'):
    if l.startswith('| ') and '.md | ' in l[:45] and '| FILE |' not in l:
        c=[x.strip() for x in l.rstrip('\n').strip().strip('|').split(' | ')]
        if len(c)==4 and (c[0][:2].isdigit() or c[0].startswith('images')): rows.append(c)
print(len(rows))
O={ # start of the old text -> own wording, None = done by hand elsewhere
'creatures grow stronger up to about':"creatures grow stronger up to the ninth playthrough at most, P680 believes (loop 8, December 2024); but P677 has heard of players at loop 20, and since 1.4.7 the menu shows levels past 10 (news, 2025-04-17)",
'about the ninth (P680)':"not proven that there is one. P680: the ninth playthrough at most, that is loop 8 (December 2024); P978: \"even up to 10 times\" (translated); P677 has seen people at loop 20; since 1.4.7 the menu shows levels past 10 (news, 2025-04-17)",
'poison and bleeding become useless':"poison and bleeding become useless; only heavy armour of tier 3 served (December 2024, before 1.4.7 let every armour rise to level 15); the pool",
'keep the bag at death; level':"keep the bag at death; stamina (N541, P930); damage by falling (P930); speed of time (N742); building at all (news, 2023-11-16); weight on buildings, \"structure integrity\", off at the start (N630, N939); creatures peaceful or none at all (P549, N242); level of the remixed yard (news, 2023-04-05, 2023-11-13, 2025-04-17; N541, P222, P510).",
'cousin of the ladybug':None,
'easy doors, buttons, robots':"doors that open as the story goes on (news, 2020-08-07); what is tested there is not described in our sources",
'not named in our sources; 029':"gear made of the parts, a chest piece at least (P804), for which one must win several times (P693); 029",
'needs parts of the first three bosses':"a lure that needs parts of the first three bosses (P693); perhaps the \"Mouldy Haogie\" that P415 names as a boss lure (guess: the studio calls this boss the Moldy Matriarch)",
'in the third loop one met two mantises':"in the third playthrough, that is loop 2, a second mantis came while the first was half beaten (P639); the posts know a \"Mini Mantis\" in the remixed yards: 3,000 Raw Science, and it does not count for the REMIX.R (news, 2025-04-17)",
'light bow shots stun flying foes':"light bow shots add to the stun bar with 75 % chance; made against flyers, but these are up again a second after they fall (N684)",
'**Turrets:** shoot pebbles':"**Turrets** (Pebblet and Pollen Turret) do not work by themselves: a player gets in, aims and shoots (news, 2022-10-28, 2025-04-09; \"no automated defenses\", N541); in 2022 one also loaded them by hand, with acorns (N297).",
'some with a chip in the shop,':None,
'one plays the seventh':"one is in loop 6, the seventh playthrough (P817: over 750 hours)",
'riding and more creatures (N950)':"more creatures (N950); large beasts that one tames and that fight beside one, and guns late in the game (P585)",
'after loop 3: P844':None,
}
out=[]; used=set()
for f,o,w,s in rows:
    k=[x for x in O if o.startswith(x)]
    if k:
        used.add(k[0])
        if O[k[0]] is None: continue
        w=O[k[0]]
    out.append((f,o,w))
print('unused',set(O)-used)
apply(out)
