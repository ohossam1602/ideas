B='/home/user/gmwork/games/081-it-takes-two/'
for f,o,n in [
('07-controls-and-interface.md',"plays well with the Deck's own controls (P655)","plays well with pad controls (P655)"),
('02-content.md','a part with "heavenly instruments" (P598, translated) is the most atmospheric one for that player, probably here or near (guess, place not said)','the "heavenly instruments" that P598 (translated) likes best for their mood are probably here or near (guess, place not said)'),
('02-content.md','when it dies in the same second as the players, the game hangs.','when it dies in the same second as the players, they are stuck.'),
('09-what-players-disliked.md','dies in the same second as the players, then nothing goes on','dies in the same second as the players, who are then stuck'),
]:
    t=open(B+f,encoding='utf-8').read(); assert t.count(o)==1,(f,o,t.count(o)); open(B+f,'w',encoding='utf-8').write(t.replace(o,n))
