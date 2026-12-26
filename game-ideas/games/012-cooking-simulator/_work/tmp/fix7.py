import io,sys
def sub(f,old,new,count=1):
    p=f; s=open(p,encoding='utf-8').read()
    n=s.count(old)
    if n!=count: print('MISMATCH',f,n,old[:60]); return
    open(p,'w',encoding='utf-8',newline='').write(s.replace(old,new)); print('ok',f,old[:40])
sub('01-gameplay.md','"Add to the pot" means into the liquid, not onto the pieces','Recipe lines such as "Add to a Pot" (`images/070-shelter-recipe-book.jpg`) mean into the liquid, not onto the pieces')
sub('03-progression-and-economy.md','8 h "if you know the tricks" (2023).','8 h for someone who knows the few tricks (German review, 2023).')
sub('03-progression-and-economy.md','Players: "money piles up with nothing to buy" (Chinese review, 2024), "money has almost no use after all repairs" (Russian review, 2026).','Players: with rising level one saves up a pile of money that cannot be spent (N696, Chinese review, 2024); after all extras and repairs there is almost nothing to spend money on (N987, Russian review, 2026).')
sub('03-progression-and-economy.md','| "4.99 on sale" for dozens of hours;','| A base game at 4.99 USD on sale for dozens of hours;')
sub('04-art-and-look.md','vegetables "behave like jumping beans" (press)','vegetables are "often behaving like jumping beans" (TheXboxHub)')
sub('05-story-and-characters.md','| Stubborn hope; the notes in the handbook are his or her voice: "I don\'t know where she gets her information from, but it\'s best to be on friendly terms with her." |','| Stubborn hope; the quest notes are written in the hero\'s voice: "I don\'t know where she gets her information from, but it\'s best to be on friendly terms with her." (quest text on `074-shelter-map-of-sector-12.jpg`) |')
sub('05-story-and-characters.md','| Players invent stories themselves | "It fell on the floor, I served it, he gave me five stars" is what they tell.','| Players invent stories themselves | They tell how food fell on the floor, was served anyway and got five stars.')
sub('06-sound-and-music.md','The kind of the other stations was not found; a reviewer counts "like five songs on each radio station".','The kind of the other stations was not found; a reviewer wishes the radio would not repeat the same songs (P698).')
sub('06-sound-and-music.md','"the kitchen is disturbingly quiet as the radio isn\'t on by default" (2020)','"the kitchen is disturbingly quiet as the radio isnt on by default" (N160, 2020)')
sub('07-controls-and-interface.md','"Cut Lemon [80 g] into Quarters [20 g]" confuses many','"Cut Lemon [80g] into Quarters [20g]" confuses many')
sub('07-controls-and-interface.md','A Japanese review counts "6 tutorial scenes, each a few minutes, with long loading" (P220 says the same in Chinese).','A Chinese review counts six tutorial scenes of only a few minutes each, with long loading between them (P220, translated in own words).')
