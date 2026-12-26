def edit(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        if s.count(a)!=1: print('MISMATCH',p,s.count(a),a[:60]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',p)
edit('03-progression-and-economy.md',[
 ("\nNo energy, no waiting times, no daily login rewards.",
  "\nContests in detail (player guide \"Detailed Achievement Guide\" on Steam, updated 2025-10-31): seven of them (Dining, Fine Dining, Veggie, Seafood, Soups and Sauces, Golden Knife, Spice). Each needs 2 to 4 fame stars and 3 to 5 of its recipes unlocked; when both are met it takes place with a 75% chance. There are 29 daily quests, and they need at least one fame star.\n\nNo energy, no waiting times, no daily login rewards."),
])
edit('12-sources.md',[
 ("| https://steamcommunity.com/app/641320/guides/ (and the English top-rated list, page 1) | list of 90 player guides |",
  "| https://steamcommunity.com/app/641320/guides/ (and the English top-rated list, page 1) | list of 90 player guides |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3115902608 | player guide on achievements: the contests and their conditions, number of daily quests |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=2707229429 | opened; the page says Steam removed the item for breaking its rules, so nothing was taken from it |"),
 ("| steamcommunity.com single guides | asked for pauses | the 90 player guides were not opened |",
  "| steamcommunity.com single guides | the site allows few requests | only two of the 90 player guides were opened (see above); the rest were not read |"),
])
