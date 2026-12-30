b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('08-what-players-liked.md',[
('The numbers "about X of 994" are own counts','The numbers with "of 994" are own counts'),
('- **Why:** it takes away the sentence "you must buy it too".','- **Why:** nobody has to persuade the other to buy it as well.'),
('- **For a new game:** see `06`.','- **Why:** the talk of the two gives each step a reason, and the tunes follow what happens (P41, P378).\n- **For a new game:** see `06`.'),
])
ed('09-what-players-disliked.md',[
('"About X of 1,000" = own count while reading;','Numbers with "of 1,000" = own count while reading;'),
('"fuck origin and fuck ea desktop and EA in general" (N102). ','"being forced to fight origin and the origin launcher made the game almost unbearable to play" (N69). '),
('- **What:** a new EA account, made only for this game, is closed within days "for cheating"; the help desk repeats the same answer.','- **What:** a new EA account, often made only for this game, is closed for good after days or weeks; the letter names only a breach of the user agreement (N24, N621), one player was told it was cheating software in an internet café (N137); the help desk repeats the same answer. One ban was lifted and then came back (N235).'),
('- **For a new game:** a button "this is stuck, put it back" for every machine.','- **For a new game:** a button that puts a stuck machine back to its start.'),
('90–94% from November 2022 to December 2023 (EA app, voice packs, picture tests)','91–94% from November 2022 to February 2024 (EA app, voice packs)'),
('94–97% since June 2024 after the launcher went.','94–97% since June 2024, after the launcher went.'),
])
