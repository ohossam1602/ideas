def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('10-similar-games.md',[
('| Sons of the Forest | 2024 | OpenCritic 78 |','| Sons of the Forest | 2024 | OpenCritic 78, Metacritic 86 |'),
('a companion who does work on a written order, seasons, freer building.','a companion, Kelvin, who gathers wood or lights fires on a written order; a second one who has to be won over slowly (Wikipedia).'),
('The wide, quiet land. "a survival game done right." (PC Gamer). Things are found, not grown, so supplies end.','"Deep, brutal, and hauntingly atmospheric" (PC Gamer).'),
('Hardly any building; alone only (from our knowledge of the reviews, guess).','Alone only, and hardly any building (our view).'),
('Redbeet Interactive, three students\' project grown large (guess); since 2016 free,','Redbeet Interactive, Sweden; since 2016 free,'),
('answers are chosen, silence too, and Delilah remembers;','answers are chosen, silence too, and they colour the friendship;'),
('4. **A cure story works** in four of these games. It carries because','4. **The search for a cure** drives Subnautica, Miasmata and Green Hell. It carries because'),
])
