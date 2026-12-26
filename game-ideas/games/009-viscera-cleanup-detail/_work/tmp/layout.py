p='../02-content.md'
s=open(p,encoding='utf-8').read()
L={
"Section 8":"station rooms with manholes; a passage ending in toxic gas, incinerator room with barrel zone (G2)",
"Splatter Station":"machine hall and corridors (guess from 014, 021); one long copper-floored corridor, side branches round the incinerator (G2)",
"Rust-Station East":"central room with two raised platforms, passages to stacking zones and incinerator, pipes overhead (G2)",
"Zero-G Therapy":"one tall hall with stairs in pink and blue light (022); incinerator on the roof",
"Evil Science":"white two-storey laboratory with lift: start area, a ward, operating room, cages, incinerator room with cells below; bathroom and locked room upstairs (G2)",
"Caduceus":"hospital rooms round a sunken green pit (guess: 027): vendor room, stairs, a metal-floored barrel room, incinerator room on two levels (G2)",
"Waste Disposal":"sewer halls with pools, pipes, stairs and side tunnels; a metal platform above the crate zone (031, 032, 097; G2)",
"Cryogenesis":"deep blue ice laboratory with creature tanks: vendor hall, alcoves, control room, a room with the bin machine and a platform (G2)",
"Unearthly Excavation":"mine with tooth pits, a security gate, red metal walkways, incinerator room up a flight of steps, locked gate to rail tunnel and altar room (G2)",
"Athena's Wrath":"one long sunlit hall with roof windows and white tiles, a glass floor panel, stairs with an alcove, an upper ledge and window bays (040, 093; G2)",
"Hydroponic Hell":"two-storey green hall full of planters: incinerator room, big greenhouse, far room, upper walkway, lift (G2)",
"Paintenance Tunnels":"narrow tunnels of an underwater base in dim blue light: bin room, main crossing with the trunk, vendor room (G2)",
"Unrefinery":"steep pipe plant without a roof: lower level with two staircases, crate zone below stairs (G2)",
"Gravity Drive":"ship with a spiked turning engine and two open shafts; red corridor, gravity control room, airlock chamber (G2)",
"Revolutionary Robotics":"company tower: reception with sofas and desk, two staircases, conference room with a city model, toilets; showroom with robots upstairs (043, 044; G2)",
"Overgrowth":"mine and factory yard in a jungle, mostly outdoors by day: tunnel out of the start area, wooded paths, a sunken forest court by the incinerator (046, 047; G2)",
"Frostbite":"snow yard with shipping containers; stairs down to an underground laboratory and an ice chamber (G2)",
"Incubation Emergency":"orange and green base with a round core on two levels; upstairs egg pods by the vendor and a room full of growth (G2)",
"Uprinsing":"yellow office house: lobby, stairs, cellar",
"Core Sample":"round white and red reactor hall and laboratories: energy core room, incinerator room under a catwalk, long upper corridors, lifts (G2)",
"Penumbra":"overgrown storage building almost without power: barrel zone on two floors, a cave ramp to a gate, tunnel with hanging bodies, containers round the incinerator, a pit monster (G2)",
"Pestilent Penitentiary":"two-storey cell block, boiler room with two stoves, dug tunnel",
}
lines=s.split('\n'); done=set()
for i,l in enumerate(lines):
    if not l.startswith('| '): continue
    c=l.split('|')
    if len(c)!=8: continue
    name=c[1].strip()
    if name in L and name not in done:
        c[4]=' '+L[name]+' '
        lines[i]='|'.join(c); done.add(name)
print(len(done), sorted(set(L)-done))
s='\n'.join(lines)
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('A careful cleaner alone needs two to five times as long.\n','A careful cleaner alone needs two to five times as long. Rooms marked G2 are named where the report guide tells where each name chip lies.\n')
open(p,'w',encoding='utf-8',newline='\n').write(s)
