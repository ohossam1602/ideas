const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("images/index.md",[
["phone off the hook, five framed family photos, pills and sweets, one warm table lamp.","phone off the hook, framed black-and-white family photos, blister packs of pills, spilled sweets, one warm table lamp."],
["A whole family in one shelf: portrait of the man, wedding, child on a horse. Story by props, no words.","A whole marriage on one shelf: a young man in a bow tie, a bearded man, two people at a garden table, the smiling couple. Story by props, no words."],
["The bloody sink with the crying foetus creature, metal bowls underneath.","The bloody white sink with the crying foetus creature, tap with two levers, bowls and a paper roll on a metal rack underneath."],
]);
fix("02-content.md",[
["| Clock cabinet | dark wooden cabinet, digital clock with light numbers, frame with torn portrait, tall plant in a pot, wine bottles, crushed cans |",
 "| Clock cabinet | tall narrow chest of six drawers, digital clock with white numbers, a few old books, crumpled paper, gold frame with the torn portrait, a dark picture and a strange eye-like one beside it, tall plant in a pot, about eight bottles and some crushed cans on the floor |"],
["| Phone cabinet | wide dark sideboard, beige phone with coiled cord, receiver off the hook, table lamp with yellowish shade, portrait of the husband, wedding picture, child pictures, sweets in torn bags, loose pills, small empty boxes |",
 "| Phone cabinet | wide dark sideboard in an alcove with rounded top corners; pale push-button phone, receiver off the hook, coiled cord; table lamp with parchment shade; black-and-white photos in frames (young man in a bow tie, bearded man, two people at a garden table, the couple), one fallen over; dusty books, small metal jars, dried rose head, cobweb; torn green sweets bag with coloured sweets, half-eaten chocolate bar; many blister packs of pills |"],
["| Floor at the corner | pink teddy bear, pills, cans, paper |","| Floor at the corner | pink teddy bear lying on its back, pill packs, cans, paper |"],
["| Radio cabinet | old portable radio with aerial and red glowing dial, dead-looking plant, keys, ashtray with cigarette ends, banana skin, broken pieces, black-and-white wedding photo, lamp with round glass, large dark landscape above |",
 "| Radio cabinet | old portable radio with aerial and small red light, plant with dark leaves, bunch of keys, ashtray with cigarette ends, banana skin, small wooden blocks, bitten chocolate bar, black-and-white wedding photo in a wooden frame (she with glasses and flowers in her hair, he with moustache), lamp with a round glass on a turned foot, large dark landscape above |"],
["| Bathroom | sink with metal bowls under it, scratched mirror, toilet, paper roll, bathtub with dark water, curtain, dirty tiles |",
 "| Bathroom | white sink with two lever taps on metal legs, bowls and paper roll on a rack under it, scratched mirror, toilet, bathtub with dark water, curtain, small dirty tiles |"],
["| Windows | tall sash windows with small panes, iron bars outside, water running down |","| Windows | tall sash windows with small panes, twisted iron bars outside, wet streaks on the glass |"],
["| Walk through the dark | 073, 074, 031 |","| Walk through the dark | 073, 031 |"],
["| Make H, E, L, L vanish; read the sentence in the foyer; repeats until done | 051, 052, 079 |","| Make H, E, L, L vanish; read the sentence in the foyer; repeats until done | 051, 052, 074, 079 |"],
["| **Cockroaches** | Normal brown ones; two joined back to back in the first scene | Run out of the bathroom, sit on walls | start, 2, 4, 5, 6, 8 | 006, 031 |","| **Cockroaches** | Normal brown ones; two joined back to back in the first scene | Run out of the bathroom, sit on walls and frames | start, 2 to 8 | 006, 031, 042 |"],
["they are here; do not trust the police; the gates open soon; 204863 | 12, 14 |","they are here; do not trust the police; the gates open soon; 204863 | 12 (the number again in 14) |"],
]);
