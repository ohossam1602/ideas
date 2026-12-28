import sys
def r(f,a,b):
    s=open(f,encoding='utf-8').read()
    if s.count(a)!=1: print("PROBLEM",f,s.count(a),a[:60]); return
    open(f,'w',encoding='utf-8').write(s.replace(a,b))
r('01-gameplay.md','An action that has just begun is then finished in the background; players use this for sleep (P514, P993).','An action that has just begun is then finished in the background; players use this for sleep (P514, P993). If you let the clock run out at 20:00 instead, unfinished work is lost (N747).')
r('01-gameplay.md','heaters burn wood, fuel or books | P238, P349 |','heaters burn wood, fuel or books; a simple one adds 3 to 5 degrees to the whole house | P238, P349, N148 |')
r('01-gameplay.md','loud, lasts several uses, also a weapon.','loud, lasts about 10 uses (N108), also a weapon.')
r('01-gameplay.md','The bag never grows (N205, P9).','The bag never grows (N205, P9). Food cannot be eaten on the way, and who leaves a place goes home (N117).')
r('01-gameplay.md','- **A neighbour with a bad plan**','- **Hungry children** want exactly two cans; other food cannot be given (N206).\n- **A young man leaves his books** with you and asks for them back after the war. In winter they burn well (P320).\n- **A neighbour with a bad plan**')
r('02-content.md','B: armed men have killed the priest;','In A a woman from the cellar who sees you digging or in the wrong place turns everybody hostile (N181, N204, N225). B: armed men have killed the priest;')
r('02-content.md','| P337, P349, N270, P238 |','; two letters of a soldier to his brother lie beside him (P506) | P337, P349, N270, P238 |')
r('02-content.md','| skilled scavenger | 15 |','| skilled scavenger: searches faster, finds 20% more (P875) | 15 |')
r('02-content.md','| Toy shop, pharmacy, museum, park |','| Factory | two soldiers hunt a civilian and shoot him | they turn on you too | P79 |\n| Flooded block | cellar full of shot people, put under water by the killers | a silent scene, no choice | P292, P79 |\n| Toy shop, pharmacy, museum, park |')
r('05-story-and-characters.md','From day 20 to 36 nothing happened','Two huge heaps of rubble in the house need a pickaxe that exists only here, and one person clears a quarter of a heap a day (P497). From day 20 to 36 nothing happened')
r('07-controls-and-interface.md','- Starting a Workshop scenario overwrote','- The save folder is `userdata`, your number, `282070` in the Steam folder; players copy it by hand (N117).\n- Starting a Workshop scenario overwrote')
