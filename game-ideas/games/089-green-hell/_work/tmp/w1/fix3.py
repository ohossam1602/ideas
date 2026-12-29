def fix(f,R):
    t=open(f).read()
    for a,b in R:
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    open(f,'w').write(t)
fix('03-progression-and-economy.md',[
('| Achievements | 68 | three hundred-hour players name them as an aim (18 in 08) |','| Achievements | 68 | an aim for a second run on a harder level (guess; 08, point 18) |'),
('the notebook, thirteen skills that rise slowly by use','the notebook, some thirteen skills that rise slowly by use'),
])
fix('07-controls-and-interface.md',[
('| Wheel with bag, crafting, body, notebook, map, sleep | C |','| Wheel with crafting, notebook, body view and more | C (hold, or switch) |'),
('; the pale end of a bar is the lost ceiling','; the dark end of a bar is the lost ceiling (our reading of the pictures)'),
('| Quest and Steam 2022 (Steam 9 June), PS VR2 2023 |','| Steam 9 June 2022; Quest and PS VR2 by December 2023 at the latest |'),
('| up to the building update (Nov 2023) |','| at least up to the building update (Nov 2023) |'),
('| story and survival without Spirits |','| without Spirits |'),
])
