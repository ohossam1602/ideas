def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('06-sound-and-music.md',[
('"All of them sound much alike" is the art of it for P835, who says that one **must** learn them.','P835 sees the art in it: there are sounds one must know, and they resemble the others.'),
('N336 finds the snake for that reason harmless.','N336 finds the snake harmless, just because it rattles.'),
('far louder than the game (P77, 2018); turned down later by a patch ("Main Menu music is too loud by default") | P77, news |','far louder than the game (P77, 2018); a patch turned it down in 2021 | P77, news |'),
('it goes on and off as long as a tapir','it goes on and off as long as a wounded tapir'),
])
