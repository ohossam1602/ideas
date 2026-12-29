def fix(f,R):
    t=open(f).read()
    for a,b in R:
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    open(f,'w').write(t)
fix('01-gameplay.md',[('a magnifying glass means "look at your arms and legs".','a magnifying glass calls for a look at arms and legs.')])
fix('08-what-players-liked.md',[('Four fixed levels and, since version 1.0, an own mix:','Five fixed levels (three until version 1.0) and, since version 1.0, an own mix:')])
fix('09-what-players-disliked.md',[
('A day lasts about 24 minutes (P783, N596), so a real day\'s meals fall into half an hour.','A day lasts about 24 minutes by players (P783, N596), about 42 by the figures in the game\'s files (01, section 4), so a real day\'s meals fall into less than an hour.'),
('The cat is placed near the player by a timer, not by a trail one could read (guess, supported by the word "spawner" in the patch notes).','The cats belong to 36 fixed places (PinDrop, from the game\'s files) and come back there after a pause, the "spawner cooldown" of the patch notes; they roam round them, and nothing on the way shows that such a place is near but the growl. So a cat that was driven off seems to come out of nothing (guess).'),
('Players say that fires and large camps draw them (N96, N767), but nothing in the game shows that rule.','The notebook says since 8 February 2019 that fire draws them (news); players add large camps (N96, N767). How long and how large, the game never shows.'),
('a mud wall takes nine bricks and the mixer gives eight (N366).','a mud wall takes nine bricks and the mixer gives eight (N366, 2021; a guide of 2024 says eight for both).'),
])
