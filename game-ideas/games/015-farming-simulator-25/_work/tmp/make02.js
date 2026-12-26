const fs=require('fs');
const G='D:/Omar Games/games/015-farming-simulator-25/';
const P=G+'_work/pages/';
const read=f=>fs.readFileSync(f,'utf8').replace(/\r/g,'');
let out=[];const w=s=>out.push(s);

// ---- tractors
const trTxt=read(P+'farmingsimulator-wiki-gg-wiki-tractors-farming-simulator-25-9c124.txt');
const trSec=trTxt.slice(trTxt.lastIndexOf('## List of tractors'),trTxt.lastIndexOf('## Tractor Categories'));
const addon={
 'JCB Fastrac 2000 4WS Series':'HF','JCB Fastrac 4000 iCON Series':'HF','JCB Fastrac 8000 iCON Series':'HF','DEUTZ-FAHR Series 6230 TTV':'HF','New Holland T8000 Series':'HF',
 'Mercedes-Benz MB-Trac 700-900':'MB','Mercedes-Benz MB-Trac 1000-1100':'MB','Mercedes-Benz MB-Trac 1100-1500':'MB','Mercedes-Benz MB-Trac 1300-1800 Turbo':'MB','Mercedes-Benz Unimog U 1800-2400':'MB','Mercedes-Benz Unimog U 527-535':'MB',
 'Versatile Nemesis':'PP','Versatile 1080 "Big Roy"':'PP','Versatile 1156':'PP','Versatile 976':'PP','Versatile DeltaTrack':'PP','Versatile MFWD':'PP','Ford 1156 Versatile':'PP','Ford 976 Versatile':'PP',
 'Valtra BH4 HiTech Series':'BA','New Holland 8030':'BA','New Holland T8 Series (South America)':'BA','John Deere 5GF Series':'BA','John Deere 8R Series':'BA','John Deere 8RX Series':'BA',
 'Case IH Steiger 715-785 Quadtrac Black Edition':'code from a toy model'};
let size='';const tr={Small:[],Medium:[],Large:[]};
for(const l of trSec.split('\n')){const h=l.match(/^### (Small|Medium|Large)/);if(h){size=h[1];continue}
 if(!size||!l.startsWith('|')||/^\| Model/.test(l))continue;const c=l.split('|').map(x=>x.trim());
 const name=c[1],price=c[4],mn=c[5],mx=c[6],yr=c[7]||'';tr[size].push({name,price,mn,mx,yr,a:addon[name]||''})}
const trCount=tr.Small.length+tr.Medium.length+tr.Large.length;
const trTable=s=>{w(`### ${s} tractors (${tr[s].length})`);w('');w('| Tractor | Price | Horsepower | Model year | Add-on |');w('|---|---|---|---|---|');
 for(const t of tr[s])w(`| ${t.name} | ${t.price} | ${t.mn===t.mx?t.mn:t.mn+'-'+t.mx} | ${t.yr} | ${t.a} |`);w('')};

// ---- harvesters
const hv=read(P+'farmingsimulator-wiki-gg-wiki-harvesters-farming-simulator-25-eaf1b.txt');
const parseRows=(txt)=>{const rows=[];let head=null;for(const l of txt.split('\n')){if(!l.startsWith('|'))continue;const c=l.split('|').map(x=>x.trim()).slice(1);if(/^Name|^Model/.test(c[0])){head=c;continue}rows.push({c,head})}return rows};
const hvA=hv.slice(hv.lastIndexOf('## Full combine harvesters list'),hv.lastIndexOf('## Full tree harvesters list'));
const hvB=hv.slice(hv.lastIndexOf('## Full tree harvesters list'));

// ---- equipment
const eq=read(G+'_work/tmp/equip.txt').split('\n');
const groups=[];let top=null,sub=null;
for(const l of eq){if(l.startsWith('## ')){top={name:l.slice(3),subs:[]};groups.push(top);sub=null;continue}
 if(l.startsWith('### ')){sub={name:l.slice(4),items:[]};top&&top.subs.push(sub);continue}
 if(l.startsWith('#### ')){const parent=sub?sub.name:'';sub={name:l.slice(5),parent:top.subs.filter(s=>!s.parent).slice(-1)[0]?.name||parent,items:[]};top.subs.push(sub);continue}
 if(!l.trim()||!top)continue;if(!sub){sub={name:'',items:[]};top.subs.push(sub)}sub.items.push(...l.split('; ').map(x=>x.trim()).filter(x=>x&&!/^Retrieved|^Category|^Hidden|^- /.test(x)))}
const what={'Drivables':'vehicles you sit in; tractors are listed above, here are trucks, cars and special drivables',
'Loaders':'lift and carry pallets, bales, logs, soil and feed',
'Trailers':'haul crops, liquids, logs, machines and bales behind a tractor or truck',
'Soil Cultivation':'prepare the ground: plough, loosen, break clods, mulch stubble, pick stones',
'Seeding':'sow grain (seeders) or plant row crops (planters); seed tanks extend capacity',
'Yield Improvements':'raise the harvest: fertiliser, slurry, manure, lime, herbicide, weeding, rolling',
'Combine Harvesting':'combines and the headers that cut each crop',
'Forage Harvesting':'chop whole plants for silage and chips',
'Grassland':'mow, turn (ted) and rake grass and hay into swaths',
'Baling':'press straw, hay, grass, silage and cotton into bales, wrap and collect them',
'Root Crops':'lift, top, clean and load potatoes and beets',
'Vegetables':'planters and harvesters for carrot, parsnip, red beet, peas, beans, spinach and onions',
'Special Crops':'cotton, sugarcane, rice, coffee and banana machines',
'Grapes and Olives':'vineyard and orchard harvesters, sprayers and pruners',
'Animals':'feed mixers, straw blowers, water and milk tanks, livestock trailers',
'Forestry':'tree harvesters, forwarders, chippers, winches, yarders, planters, stump mulchers',
'Miscellaneous':'snow blades and salt spreaders, weights, tanks, buckets, water, firefighting and fishing gear',
'Hand Tools':'carried by the player: saws, brushes, spray cans, rods'};

// ---- production chains
const pc=read(P+'bloxodes-com-wiki-farming-simulator-25-production-chains-ede3e.txt').split('\n');
const prods=[];let cur=null,mode='';
for(const l of pc){if(l.startsWith('### ')){cur={name:l.slice(4).trim(),in:[],out:[]};prods.push(cur);mode='';continue}
 if(!cur)continue;const t=l.trim();if(/^Input Materials/.test(t)){mode='in';continue}if(/^Output Goods/.test(t)){mode='out';continue}if(/^Crop and Animal Sources/.test(t)){mode='';continue}
 if(!mode||!t)continue;const v=t.replace(/^- /,'');(mode==='in'?cur.in:cur.out).push(v)}
const realProds=prods.filter(p=>p.in.length&&p.out.length);
const price={'Grain Mill':'36,000 / 288,000','Dairy':'36,000 / 210,000','Sugar Mill':'36,000 / 240,000','Oil Mill':'36,000 / 240,000','Sawmill':'36,000 / 150,000 / 300,000','Paper Factory':'525,000','Spinnery':'36,000 / 180,000','Soup Factory':'405,000','Cement Factory':'370,000','Cooper':'300,000','Bakery':'36,000 / 150,000','Carpentry':'36,000 / 300,000','Tailor Shop':'36,000 / 240,000','Rope Maker':'300,000','Cereal Factory':'240,000','Potato Processing Plant':'360,000','Potato Processing':'360,000','Canning Factory':'36,000 / 330,000','Preserved Food Factory':'36,000 / 330,000','Grape Processing Unit':'36,000 / 240,000','Biogas Plant':'435,000 / 875,000 / 1,180,000','Rock Crusher':'99,000','Wagon Builder':'425,000','Playground Maker Hall':'150,000'};

// ---- achievements
const ach=read(G+'_work/steam/achievements.md');
const aBody=ach.slice(ach.indexOf('ACHIEVEMENTS (45)'));
const list=[];const lines=aBody.split('\n').map(x=>x.trim()).filter(Boolean);
for(let i=0;i<lines.length;i++){if(lines[i].startsWith('# ')){const name=lines[i].slice(2).trim();let desc='',pct='';let j=i+1;while(j<lines.length&&!lines[j].startsWith('# ')){if(/^\d+(\.\d+)?%$/.test(lines[j]))pct=lines[j];else if(!desc)desc=lines[j];j++}if(pct)list.push({name,desc,pct})}}
const guide=read(P+'bisecthosting-com-blog-farming-simulator-25-achievements-guide-trophies-explained-secrets-0decb.txt').split('\n');
const gl=[];let g=null;for(const l of guide){if(l.startsWith('###')){g={name:l.replace(/^###\s*/,'').trim(),desc:'',how:''};gl.push(g);continue}if(!g)continue;const d=l.match(/Description:\s*(.*)/);if(d)g.desc=d[1].trim();const h=l.match(/How to Get:\s*(.*)/);if(h)g.how=h[1].trim()}
const norm=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,'');
const short=h=>h.replace(/ This achievement triggers even.*$/,'').replace(/ The trophy triggers even.*$/,'').replace(/ Completing these tasks under contracts.*$/,' Contract work counts.').replace(/ Use a chainsaw or forestry machinery to claim this achievement\./,'').replace(/ or 2\.5 acres| or 250 acres/g,'').replace(/ Advancing the system clock.*$/,'').replace(/ Breeding water buffalos don.t count.*$/,' Buffalo do not count.').replace(/ Fixing the same vehicle.*$/,'').replace(/ Selling any amount.*$/,'');
const achRows=gl.filter(x=>x.name||x.desc).map(x=>{const m=list.find(a=>norm(a.name)===norm(x.name))||(x.name?null:list.find(a=>norm(a.desc)===norm(x.desc)));let flag="";if(m&&x.desc&&norm(m.desc)!==norm(x.desc))flag=" (the guide pairs name and text differently; doubtful)";return "| "+(x.name||"(name missing in guide)")+" | "+(m?m.desc:x.desc)+" | "+short(x.how)+flag+" | "+(m?m.pct:"rare, not shown")+" |"});

// ================= write
w('# Farming Simulator 25: content');
w('');
w('The full inventory: maps, modes, crops, animals, trees, factories, buildings, machines, add-ons, achievements and brands. Sources are named at each table; all were read 2026-12-25 (addresses in 12-sources.md). Where a list is taken from a third-party page it may lag behind the newest patch. "Add-on" marks: HF = Highlands Fishing, BA = Beans & Alpacas, PP = Plains & Prairies, MB = Mercedes-Benz Trucks.');
w('');
w('## Size of the game at a glance');
w('');
w('| Thing | Amount | Source |');
w('|---|---|---|');
w('| Machines and tools | more than 400 from more than 150 makers at release; the wiki list of base plus add-ons runs to about 780 entries (some twice, some are objects) | Steam; wiki |');
w(`| Tractors | ${trCount} models in the wiki table (47 at release) | wiki |`);
w('| Field crops | 25 in the base game (5 new), plus onions, bananas, coffee in add-ons | Steam; manual |');
w('| Maps | 3 in the base game, 3 free extra maps, 2 in paid add-ons | wiki |');
w('| Achievements | 45 | Steam |');
w('| Save slots | 20 are mentioned in the patch notes | official news |');
w('');
w('## Game modes');
w('');
w('There is no mission list or campaign. A save is one farm on one map, started as New Farmer, Farm Manager or Start from Scratch (see 01). Inside it: free farming, contracts for neighbours, community construction projects, collectibles, achievements. Online co-op can be hosted from a save or run on a dedicated server. A one-time guided tour exists on Riverbend Springs only.');
w('');
w('## Maps (the "levels")');
w('');
w('| Map | Setting | Layout and sights | New or special | Starting kit (New Farmer) | Find | Source |');
w('|---|---|---|---|---|---|---|');
w('| Riverbend Springs | Arkansas, USA | a huge winding river with many creeks; cable ferry, houseboats, floating restaurant, town of brick buildings, water tower, paper mill, rope works, cement works, sunflower farm; a train to an older map (Goldcrest Valley); 76 fields | "celebrating water"; the only guided tour | MF 8570 combine with header and header cart, Challenger MT635, John Deere 3650, John Deere 980 cultivator, Great Plains seeder, Farmtech trailer; 3 Angus cows and bees | 25 historic machine parts | wiki; official preview |');
w('| Hutan Pantai | East Asia | rice paddies and terraces, traditional village, temple grounds, neon port city, elevated highways and hanging train bridges, lighthouse; farming flows from south-west to the port in the north-east; 46 fields | rice in two kinds, narrow streets; some town shops stay shut unless supplied; no guided tour | 5 fields (3 rice ready to cut, 1 ploughed, 1 cultivated), AGCO White 8510, Iseki rice planter and harvester, Ape 50 three-wheeler, Lizard Dragon truck, MF 8570 combine, beehive with 33 hives, mushroom and rice-seedling greenhouses, silo | 25 crop orbs | wiki; official preview |');
w('| Zielonka | Central Europe (Poland) | ponds, a quaint village, brick water tower; a train to Erlengrat (an older map) | returns from the Farming Simulator 22 Premium Expansion | same machines as Riverbend | 50 golden apples | wiki |');
w('| Silverrun Forest (free, 2025-02-26) | forest | remake of a Farming Simulator 22 Platinum Expansion map, made for logging; cable yarders work there | free | - | - | wiki |');
w('| HORSCH AgroVation (free, 2025-03-05) | Central Europe | remake of a Farming Simulator 22 pack map built with the machine maker HORSCH | free | - | - | wiki |');
w('| Swiss Future Farm (free, 2026-12-09) | Tänikon, Switzerland | a real research farm rebuilt, with its fields | free; first made as a fan map by "Oxygendavid" | - | - | official news |');
w('| Kinlaig (Highlands Fishing) | Scotland | port town, two castles (one a ruin to rebuild), lighthouse, shipwrecks, stone circles, railway viaduct, windmill | fishing and fish farming, onions, Highland cattle; 12 message bottles tell a captain\'s story | New Holland T8000, JCB Fastrac 2000, Knoche cultivator, HORSCH seeder, MF 8570, mower, forage wagon, Skoda Octavia and more | 12 bottles | wiki |');
w('| Catuai (Beans & Alpacas) | Brazil-inspired | red earth, winding river, small colourful town, stilt houses, coffee slopes | dry and rainy season instead of snow, calendar flipped (February is summer), coffee, bananas, alpacas, Brahman cattle, buildings weather and can be repainted, parrots and caimans | - | 40 dinosaur bones | official news; wiki |');
w('');
w('## Crops');
w('');
w('Yields, prices (easy / normal / hard, per 1,000 litres), seed and months from the official Academy growth charts (2026). Where the older game manual differs, its figure follows after "m:". Grapes and olives were doubled by patch 1.5 (2025-01-28), which explains two of the gaps; for the others no patch line was found.');
w('');
w('| Crop | Yield l/ha | Price easy/normal/hard | Seed l/ha | Months to grow | Plant | Harvest |');
w('|---|---|---|---|---|---|---|');
[['Wheat','17,800','1,011 / 674 / 337','308','10','Sep-Oct','Jul-Aug'],['Barley','19,200','939 / 626 / 313','265','9','Sep-Oct','Jun-Jul'],['Oat','11,400','1,596 / 1,064 / 532','340','4','Mar-Apr','Jul-Aug'],['Canola','11,600','1,809 / 1,206 / 603','49 (m: 7)','11','Aug-Sep','Jul-Aug'],['Sorghum','16,400','1,290 / 860 / 430','351 (m: 35)','4','Apr-May','Aug-Sep'],['Soybeans','9,000','2,334 / 1,556 / 778','214','6','Apr-May','Oct-Nov'],['Corn (maize)','18,400','1,140 / 760 / 380','531 (m: 53)','6','Apr-May','Oct-Nov (m: Aug-Nov)'],['Sunflowers','10,400','2,019 / 1,346 / 673','143','7','Mar-Apr','Oct-Nov'],['Potatoes','82,600','666 / 444 / 222','3,733','5','Mar-Apr','Aug-Sep (m: Aug-Oct)'],['Sugar beet','115,600','516 / 344 / 172','341 (m: 34)','7','Mar-Apr','Oct-Nov'],['Cotton','9,940','3,756 / 2,504 / 1,252','50','8','Feb-Mar','Oct-Nov'],['Sugarcane','226,800','357 / 238 / 119','12,000','7','Mar-Apr','Oct-Nov'],['Rice (paddy, new)','13,200','3,300 / 2,200 / 1,100','156','4','Apr-May','Aug-Sep'],['Long grain rice (new)','18,000','1,590 / 1,060 / 530','500','5','Apr','Sep'],['Peas (new)','19,200 (m: 9,600)','3,120 / 2,080 / 1,040','1,500 (m: 250)','4','Mar-Apr','Jul-Sep'],['Green beans (new)','13,950','2,160 / 1,440 / 720','280','4','Apr-Jun','Aug-Nov'],['Spinach (new)','46,200 (two cuts)','660 / 440 / 220','10','3','Mar-May','all year'],['Carrots','154,000','396 / 264 / 132 (the chart misprints 664)','10','4','Apr-Jul','Aug-Nov'],['Parsnips','139,000','393 / 262 / 131','10','4','Apr-Jun','Aug-Nov'],['Red beet','115,600','366 / 244 / 122','40','4','Apr-Jun','Aug-Nov'],['Grapes','36,800 (m: 18,400)','1,809 / 1,206 / 603','set in build mode','6','Mar-May','Sep-Oct'],['Olives','36,800 (m: 18,400)','1,809 / 1,206 / 603','set in build mode','7','Mar-Jun','Oct'],['Poplar','132,540 (m: 56,400)','120 / 80 / 40','1,500','13','Mar-Aug','all year'],['Grass','87,400','135 / 90 / 45','120 (m: 160)','2','Mar-Nov','all year'],['Oilseed radish','catch crop','not harvested; worked in for one fertiliser step','-','-','Mar-Oct','-'],['Onions (HF)','70,000','750 / 500 / 250','5','6','Mar-Apr','Aug-Sep'],['Bananas (BA)','15,400','750 (easy)','plantation','7','all year','all year'],['Coffee cherries (BA)','36,800','2,190 (easy)','plantation','8','Sep-Nov','May-Aug']].forEach(r=>w('| '+r.join(' | ')+' |'));
w('');
w('**Greenhouse produce** (water only): lettuce, tomatoes, strawberries, garlic, chilli, spring onion, napa cabbage; **mushroom houses** (dark): oyster and enoki mushrooms; **rice greenhouse**: rice seedlings (manual).');
w('');
w('## Animals');
w('');
w('| Animal | Kinds | Product | Notes |');
w('|---|---|---|---|');
w('| Chickens | hens and roosters | eggs | no water needed; wheat, barley, sorghum or feed |');
w('| Sheep | 4 breeds (looks only) | wool | grass or hay |');
w('| Goats (new) | 1 | goat milk | live in sheep pens |');
w('| Cows | Brown Swiss, Holstein (milk); Angus, Limousin (meat) | milk, manure, slurry, calves | calf stages at 0, 6, 18 months |');
w('| Water buffalo (new) | 1 | buffalo milk, manure, slurry | live on cow pastures |');
w('| Pigs (**not for ours**) | 3 breeds | manure, slurry, animals to sell | replace with turkeys or ducks |');
w('| Horses | 8 coats: grey, pinto, palomino, chestnut, bay, black, seal brown, dun | trained horses to sell | ride and brush them |');
w('| Bees | hives in 5 types | honey | raise yields of canola, potatoes, sunflowers nearby |');
w('| Highland cattle (HF) | 1 | meat, breeding, manure | shaggy, horned |');
w('| Alpacas (BA) | 4 colours | alpaca wool | walked on a lead |');
w('| Brahman cattle (BA) | 1 | - | - |');
w('| Dogs | farm dog; Border Collie added in patch 1.14 | company | can be petted |');
w('| Wild | deer; boar (Vredo add-on, damage crops); caimans and parrots on Catuai; fish on Kinlaig | - | - |');
w('');
w('**Animal housing and prices** (official Academy charts; capacity "+" means at least):');
w('');
w('| Housing | Capacity and price |');
w('|---|---|');
w('| Cow pasture | 7+ for 15,000+ |');
w('| Cow barns for breeding only | 35+ for 85,000+; 99+ for 170,000+ |');
w('| Cow barns with milk | 50+ for 254,000+; 96+ for 518,500+ |');
w('| Cow barn with feeding robot | 93+ for 722,500+ |');
w('| Highland cattle | pasture 7+ for 15,000; barns 78+ for 147,000, 86+ for 432,500 and 443,500; robot barn 96+ for 722,500 |');
w('| Horse pasture | 11+ for 55,000+ |');
w('| Horse barns | 9+ for 25,000+; 13+ for 110,000+; 16+ for 118,500+ and 125,000+ |');
w('');
w('Prices of sheep, goat, pig and chicken housing: not found (looked in the Academy and wiki pages saved).');
w('');
w('## Trees (official chart, months to grow)');
w('');
w('American elm 8.7; aspen 12.7; beech 12.7; Erman\'s birch 12.7; boxelder 12.7; cherry 12.7; Chinese elm 12.7; downy serviceberry 14; golden rain tree 14; Japanese zelkova 14; northern catalpa 24; oak 4.8; shagbark hickory 24; Amur lime 24; apple 7.2; lodgepole pine 13.2; Scots pine 24; Manchurian red pine 24. Conifers give timber (tree harvester), deciduous trees give wood chips (chainsaw).');
w('');
w('## Factories and production chains');
w('');
w('Inputs and outputs from a third-party wiki (bloxodes), checked against the official chart (picture 085). Prices from a third-party list (g-portal, January 2025, shown in euro there; some may cover a whole chain): treat as rough.');
w('');
w('| Factory | Takes | Makes | Price (rough) |');
w('|---|---|---|---|');
for(const p of realProds)w(`| ${p.name} | ${p.in.join(', ')} | ${p.out.join(', ')} | ${price[p.name]||'-'} |`);
w('| Piano Manufacture, Wagon Builder, Playground Maker | planks and boards (wagons also fabric and rope) | pianos, stagecoaches, toy tractors | 425,000 (wagon), 150,000 (toy hall) |');
w('');
w('Also in the manual: biogas plants take slurry, manure, silage and cut sugar beet and give electricity, digestate and methane; with Pumps n\' Hoses you can build your own. Wind turbines, solar panels and generators give passive income.');
w('');
w('## Placeable buildings and decoration (wiki list)');
w('');
w('- **Storage and vehicles:** AGI garage, AGI flat-bottom bin with dryer, small, medium and large bunker silos, three silo extensions, charging station, 5 electricity generators, 3 diesel tanks.');
w('- **Selling:** small and big farmer\'s kiosk (roadside stall).');
w('- **Animals:** chicken barn and 3 coops, small and large cow barns, dog house, horse barns, pig barns, sheep barn, goat barn, calf shed, cow stable, 5 beehives, honey pallet point.');
w('- **Built with delivered material:** 2 farmhouses, 3 farm buildings, 4 garages.');
w('- **Fences:** 17 Asian, 20 European, 17 American kinds, plus animal and net fences.');
w('- **Decoration:** benches, chess table, garden swing, rocking chair, canoe, rafts, boats, clothes lines, flower pots and stands, barrels, bins, garden wells, old water pump, garden tyre swing, pool, sunflower signs and painted silo, donation box, eagle figure, fountain stand, grill, scarecrows, stone statues, old farm wagon.');
w('- **Landscaping:** raise, lower, flatten and paint ground, plant trees and plants.');
w('');
w('## Construction projects and collectibles');
w('');
w('Grain Elevator Museum and playground ship (Riverbend); temple grounds (Hutan Pantai); castle and windmill (Kinlaig); research centre and museum (Catuai); repeatable: wagon works "Silver Shaft Wagons, since 1904" (a wagon needs 8,400 long boards, 2,016 fabric, 1,008 rope), toy tractor hall (8,400 boards and 2,016 long boards per toy tractor), piano maker. Collectibles: 25 machine parts, 25 crop orbs, 50 golden apples, 12 bottles, 40 dinosaur bones.');
w('');
w('## Contract (job) types');
w('');
w('Ploughing, cultivating, sowing, fertilising, hoeing, weeding, spraying, harvesting, mowing, baling, bale wrapping, stone picking, rock breaking, wood transport, deadwood removal; add-ons add emergency calls and boar jobs (wiki; bisecthosting).');
w('');
w('## Weather and events');
w('');
w('Sun, cloud, rain, fog, snow, hail, twister (at most once a year), dry and rainy season on Catuai; emergencies (free pack): 10 in 4 scenarios, including fire, oil spill, car crash and a cat in a tree; wild boar damage (Vredo).');
w('');
w('## Vehicles and tools');
w('');
w(`All lists below come from the community wiki (${trCount} tractors; equipment list of about 780 entries, base game and add-ons mixed). Prices are base prices at normal difficulty in the wiki table.`);
w('');
trTable('Small');trTable('Medium');trTable('Large');
w('### Combine harvesters');
w('');
w('| Combine | Engine | Top speed | Grain tank | Headers |');
w('|---|---|---|---|---|');
for(const r of parseRows(hvA)){const c=r.c;w(`| ${c[0].replace(/ \(.*\)$/,'')} | ${c[1]} | ${c[3]} | ${c[7]||''} | ${c[6]||''} |`)}
w('');
w('### Tree harvesters');
w('');
const hb=parseRows(hvB);
if(hb.length){const h=(hb[0].head||[]);const drop=h.indexOf('Image');const keep=a=>a.filter((x,i)=>i!==drop);w('| '+keep(h).join(' | ')+' |');w('|'+keep(h).map(()=>'---').join('|')+'|');for(const r of hb)w('| '+keep(r.c).map(x=>x.replace(/ \(.*\)$/,'')).join(' | ')+' |')}
w('');
w('### All other machines, by shop group');
for(const gr of groups){if(!gr.subs.length)continue;w('');w(`#### ${gr.name}`);if(what[gr.name])w(`*What they do:* ${what[gr.name]}.`);
 for(const s of gr.subs){if(gr.name==='Drivables'&&/Tractors$/.test(s.name))continue;if(!s.items.length)continue;const label=s.name?(s.parent&&s.parent!==s.name?`${s.parent}, ${s.name}`:s.name):'';w(`- ${label?'**'+label+':** ':''}${[...new Set(s.items)].join('; ')}`)}}
w('');
w('## Paid and free add-ons (official add-on page, US prices)');
w('');
w('| Add-on | Date | Price | What is in it |');
w('|---|---|---|---|');
[['MacDon Pack (pre-order bonus)','2024-11-12','4.99','5 machines; adds swathing'],['New Holland CR11 Gold','2024-11','0.99','gold combine and header'],['NEXAT Pack','2025-03-11','9.99','a wide-span carrier that does all field jobs, 12 machines'],['Precision Farming 3.0','2025-05-08','free','soil sampling, section control, tramlines, subsidies, 6-7 items'],['Plains & Prairies','2025-06','9.99','20+ American machines, Ford, Versatile "Big Roy"'],['Straw Harvest','2025-08-12','free','straw pellets, hall with crane, palletiser'],['Mercedes-Benz Trucks','2025-09-09','12.99','17 trucks, Unimog, MB-trac'],['Highlands Fishing (expansion)','2025-11-04','29.99','38 items; map Kinlaig, fishing, onions, Highland cattle'],['JCB World\'s Fastest Tractor','2025-11-18','1.99','one record tractor (243 to 247 km/h by source)'],['Vredo Pack','2026-03-24','7.99','12 machines; overseeding, wild boar'],['Emergency Pack','2026-06-25','free','10 emergency missions, fire engines'],['SKY Agriculture','2026-06-30','9.99','12 tools with dirt that shakes off'],['Pumps n\' Hoses','2026-09-08','free','slurry hoses, separation, own biogas plant'],['Beans & Alpacas (expansion)','2026-10-27','29.99','30 items; map Catuai, coffee, bananas, alpacas'],['Year 1 Season Pass','2025','39.99','3 packs and Highlands'],['Year 2 Season Pass','2025-11-24','34.99','Vredo, SKY, Beans & Alpacas; bonus JCB']].forEach(r=>w('| '+r.join(' | ')+' |'));
w('');
w('## Free content updates (patch plus machines)');
w('');
const wk=read(P+'farmingsimulator-wiki-gg-wiki-farming-simulator-25-e3dd4.txt').split('\n');
w('| Date | Update | Content |');
w('|---|---|---|');
for(const l of wk){const c=l.split('|').map(x=>x.trim());if(c.length>=5&&/^\d{1,2} \w+ 202[5-6]$/.test(c[1])&&/Content Update/.test(c[3]))w(`| ${c[1]} | ${c[3]} | ${c[4].slice(0,160)} |`)}
w('');
w('## Achievements (45; share of Steam players, 2026-12-25)');
w('');
w('Names and texts from Steam, unlock conditions from a third-party guide (bisecthosting). Helpers\' work counts; progress is per save.');
w('');
w('| Name | Text | How to get it | Players |');
w('|---|---|---|---|');
achRows.forEach(r=>w(r));
w('');
w('Three Little Piggies (breed pigs) is **not for ours**.');
w('');
w('## Brands (wiki list)');
w('');
w(read(G+'_work/tmp/brands.txt').split('\n').filter(Boolean).map(s=>s.replace(/ - brand.*$/,'')).join('; '));
w('');
fs.writeFileSync(G+'02-content.md',out.join('\n'));
console.log('tractors',trCount,'small',tr.Small.length,'med',tr.Medium.length,'large',tr.Large.length,'prods',realProds.length,'ach',achRows.length,'unmatched',achRows.filter(r=>r.includes('condition not found')).length,'groups',groups.map(g=>g.name+':'+g.subs.length).join(' '));
