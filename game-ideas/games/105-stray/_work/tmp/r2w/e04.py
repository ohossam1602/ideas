exec(open('_work/tmp/r2w/ed.py').read())
A=open('_work/tmp/r2w/04area.md',encoding='utf8').read()
def a(x,y):
    global A
    assert A.count(x)==1,x; A=A.replace(x,y)
a('A small room, crowded to the ceiling, the only one where nothing hunts; shelves overhead','A small crowded room, the first place where nothing hunts; shelves overhead')
a("; hardly any sky | The same"," | The same")
a('Low rooms, one window or shutter to the street;','Small rooms, one window to the street;')
a('eyes as large as the cat, gate','great red-rimmed eyes, gate')
a('that opens ring by ring','that opens layer by layer (TV Tropes)')
a('only the mural of chapter 3 and the false sky of the Jail remind one of it','only the painted beach of chapter 3, its postcard and the false sky of the Jail remind one of it')
a('''The whole city from above, to see how the areas lie to each other: `037-view-over-the-walled-city.jpg` (orange fire and cranes below left, a wall with a row of lamps, coloured signs above right).''','''How the areas lie to each other shows `037-view-over-the-walled-city.jpg` (see Landmarks). Not laid to a chapter, because neither picture nor player says it: the round tunnel of `029-round-tunnel-with-rubble.jpg` and `058-tunnel-from-the-cats-eye.jpg`, the red room of `012-cat-behind-red-neon-arrow.jpg` and `049-portrait-red-room.jpg`, the fence of `050-cat-at-the-fence-with-padlocks.jpg`.''')
f=F('04-art-and-look.md')
f.cut('## Colours and light, area by area','**How the light is made.**',A+'\n')
f.cut('## The empty screen','## Quality and performance','## The empty screen\n\nOutside talk and bag nothing lies over the picture. How prompts and text boxes look: 07, "What is on the screen".\n\n')
f.r("The first daylight","The first daylight") if "The first daylight" in f.t else None
f.save()
