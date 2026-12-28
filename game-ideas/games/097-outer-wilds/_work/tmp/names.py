import json,re
T={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); T[d['n']]=d.get('text') or d.get('review') or ''
news=open('steam/news.md',encoding='utf8').read()+open('steam/achievements.md',encoding='utf8').read()+open('steam/store.md',encoding='utf8').read()
names="""Timber Hearth;Attlerock;Ember Twin;Ash Twin;Hourglass Twins;Brittle Hollow;Hollow's Lantern;Giant's Deep;Dark Bramble;Interloper;Quantum Moon;Sun Station;White Hole;White Hole Station;Southern Observatory;Orbital Probe Cannon;Probe Cannon;Probe Tracking Module;Ash Twin Project;High Energy Lab;Sunless City;Lakebed Cave;Escape Pod;Black Hole Forge;Tower of Quantum Knowledge;Tower of Quantum Trials;Quantum Trials;Hanging City;Old Settlement;Crossroads;Gravity Cannon;Radio Tower;Stranger;Endless Canyon;Starlit Village;Statue Island;Statue Workshop;Construction Yard;Bramble Island;Quantum Grove;Quantum Shard;Quantum Moon Locator;Eye of the Universe;Eye Signal Locator;Anglerfish Overlook;Anglerfish;Vessel;Feldspar;Riebeck;Chert;Gabbro;Esker;Solanum;Prisoner;owl-elk;Owlk;Slate;Hornfels;Hal;Gossan;Nomai;Hearthian;ghost matter;Outer Wilds Ventures;zero-g;model rocket;Signalscope;Scout;translator;rumor mode;ship log;meditat;End Times;Final Voyage;14.3 Billion;Travelers;Northern Glacier;Nomai Grave;Volcanic Testing;Museum;Observatory;Satellite;Forbidden Archive;Hidden Gorge;Cinder Isles;River Lowlands;Shrouded Woodlands;Abandoned Temple;Sealed Vault;Vision Torch;Artifact;warp core;Advanced Warp Core;Nomai Mine;Nomai shuttle;shuttle;Echoes of the Eye;dream world;simulation;Escall;reduced frights;Reduced;jellyfish;cyclone;Quantum Caves;Bramble seed;seed""".split(';')
for n in names:
    p=re.compile(re.escape(n).replace("'","['’]"),re.I)
    h=[k for k,v in T.items() if p.search(v)]
    print(n,'| rev',len(h),h[:6],'| news',len(p.findall(news)))
