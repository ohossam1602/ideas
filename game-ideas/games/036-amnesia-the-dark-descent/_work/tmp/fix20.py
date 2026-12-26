import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('10-similar-games.md', "- **Does better:** stronger writing and a richer voice for the story; an electric lantern that never runs out, so nothing is hunted in drawers.\n- **Does worse:** no inventory, no oil, no sanity;",
    "- **Does better:** Game Informer praised its \"wonderful, affecting stories\" and atmosphere; an electric lantern, so there is no oil and no tinderboxes to hunt for.\n- **Does worse:** no inventory, no oil, no sanity;")
# 1 breakable things
rep('01-gameplay.md', "that some things can be broken (a cracked window, a weak wall, a pipe jerked to and fro), which is needed late and without a hint (N389, N502, N725), that the side story is in the start window.",
    "that some obstacles can be broken (one player found that a message said a wall could not be broken, N502; a cracked window hardly looks cracked, N389; a rusty pipe must be jerked to and fro, met about 60% into the game with no hint, N725), that the side story is in the start window.")
rep('07-controls-and-interface.md', "that some things can be broken (a cracked window, a weak wall, a pipe jerked to and fro; needed late, N389, N502, N725)",
    "that some obstacles can be broken: a wall with a message saying it cannot be (N502), a cracked window that hardly looks cracked (N389), a rusty pipe to be jerked to and fro about 60% into the game (N725)")
# 2 guest room
rep('02-content.md', "behind a crooked picture stands a jar with the Machine Room key: smash it",
    "behind a painting a bottle holds the Machine Room key: take the painting down and throw the bottle to break it")
# 7
rep('02-content.md', "**The 21 notes by area** (titles as in the game, GamePretty's list;", "**The 21 notes by area** (titles as GamePretty lists them;")
# 8, 9
rep('03-progression-and-economy.md', "| missable | the tinderboxes of the first Nave visit cannot be taken later (GamePretty), which catches achievement hunters |",
    "| missable | the tinderboxes of the first Nave visit cannot be taken later (GamePretty) |")
rep('03-progression-and-economy.md', "The route misses 36 of the 151, the number a player also gives for the achievement (P723).",
    "The route misses 36 of the 151, the number a player also gives for the achievement (P723). The totals per part come from the list's running count; two boxes in it have no stated place.")
