def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('06-sound-and-music.md',[
('animal sounds and a new spoken line for the first fire (September 2018)','animal sounds and a new spoken line for lighting a fire (October 2018)'),
('better background system, new peccary (2019); footsteps of men that were too quiet (2019); sound in 5.1 (2019); no more sound when paused in a talk (2021)','footsteps of men that were too quiet, new peccary, a better system for the background, sound in 5.1 (all 2019); new sounds for the tribes (December 2020); no odd noise when one pauses in a talk (July 2021)'),
('Splash cut off, steps on water wrong (N548)','A splash that breaks off, nothing muffled by distance (N548)'),
])
