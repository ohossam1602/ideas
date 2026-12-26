import os, re
base = "D:/Omar Games/games/051-among-the-sleep/"
exec(open(base + "_work/tmp/patch1.py", encoding="utf-8").read().split('patch("07-controls')[0])
full = {f[:3]: f for f in os.listdir(base + "images") if f.endswith(".jpg")}
def p(*n):
    return ", ".join(f"`{full[x]}`" for x in n)

patch("04-art-and-look.md", [
 ("A chair is five or six clear parts, a tree is a straight tube, a drawer is a box with one round knob. Little fine detail, much readable outline.",
  f"A chair is five or six clear parts ({p('111')}), a tree is a straight tube ({p('061')}), a drawer is a box with two round knobs ({p('007','082')}). Little fine detail, much readable outline."),
 ("The further the child gets from its own house, the more crooked the world.", f"The further the child gets from its own house, the more crooked the world ({p('103','105','073')}; compare the straight room in {p('005')})."),
 ("It gives toys and furniture the same family look.", f"It gives toys and furniture the same family look (table top: {p('006')}; planks: {p('046')}; frames: {p('029')})."),
 ("- **Round things are friendly or important:** ball, jars, the big round door, valve, owl stones. **Long thin things are hostile:** branches, hair, arms, coat, chair legs.",
  f"- **Round things are friendly or important:** ball ({p('006')}), jars and the big round door ({p('086')}), valve ({p('031')}), owl stones ({p('039')}). **Long thin things are hostile:** branches ({p('043')}), hair and arms ({p('108','109')}), coat ({p('091')}), chair legs ({p('079')})."),
 ("| the player looks up at everything |", f"| the player looks up at everything ({p('006','057')}) |"),
 ("but then right for the stressful feeling (player, 2022) |", f"but then right for the stressful feeling (player, 2022). {p('016','021')} |"),
 ("| can be set from 60 to 90 (PCGamingWiki) | - |", f"| can be set from 60 to 90 (PCGamingWiki; the slider in {p('116')}) | - |"),
 ("makes some people sick (09, point 8) |", "makes some people sick (09, point 8); no still can show it |"),
 ("| dreamlike; hides simple models |", f"| dreamlike; hides simple models ({p('020','057')}) |"),
 ("violet corridor, green bottle.", f"violet corridor, green bottle ({p('021','046','075')})."),
 ("the child goes where something glows.", f"the child goes where something glows ({p('043','054')})."),
 ("That is cheaper than a new level and stronger.", f"That is cheaper than a new level and stronger ({p('005')}, then {p('016')})."),
 ("4. Colour is progress: the jars light up one after another.", f"4. Colour is progress: the jars light up one after another ({p('034')}, then {p('086')})."),
 ("5. White is kept for one thing only, the memories and the way home, so the player understands it without words.",
  f"5. A glowing white shape means a memory or a way out ({p('027','070','025','088')}), so the player understands it without words. The other glowing white things are the monsters' eyes ({p('066','091')})."),
 ("never photographic. Cloth shows a coarse weave, wallpaper a soft relief, copper a painted highlight.",
  f"never photographic ({p('020')}). Cloth shows a coarse weave ({p('009')}), wallpaper a painted pattern of clouds, stripes or flowers ({p('005','098','023')}), copper a painted highlight ({p('031')})."),
 ("- Teddy's fur is painted in tufts, not made of hairs.", f"- Teddy's fur is painted in tufts, not made of hairs ({p('096')})."),
 ("posters of a penguin, a snowman and a bear, books", f"posters of a penguin, a snowman and a bear ({p('005')}), books"),
 ("adult things dark and heavy.", f"adult things dark and heavy ({p('005')} against {p('098','071')})."),
 ("is filled with a blob of clothing texture\".", "is filled with a blob of clothing texture\" (no still in the set shows either)."),
 ("small belly, bare or socked feet |", f"small belly, bare or socked feet. {p('009','081','020')} |"),
 (f"seen from below she is a tower. {p('015')} |", f"seen from below she is a tower. {p('015','094')} |"),
 ("a bright figure in the Prologue's flashbacks (Wikipedia) |", "a bright figure in the Prologue's flashbacks (Wikipedia); no picture of him in the set |"),
 ("What works: each monster is a black outline with two white points.", f"What works: each monster is a black outline with two white points ({p('066','108','091')})."),
 ("What does not: the mother's face. Players", f"What does not: the mother's face ({p('094')}). Players"),
 ("with \"clenched fists waving around\" (2016). In the pause menu", f"with \"clenched fists waving around\" (2016). Crawling is seen in {p('020')}. In the pause menu"),
 ("later he rides on the child's back.", f"later he rides on the child's back ({p('095','013')})."),
 ("(\"particularly stiff\", Nerdly, 2019-05-31). In the last scene she sits with her head down or her hand before her face (111, 112).",
  f"(\"particularly stiff\", Nerdly, 2019-05-31; {p('015')}). In the last scene she sits with her head down or her hand before her face ({p('111','112')})."),
 ("one calls the movement very smooth but slow (2016).", "one calls the movement very smooth but slow (2016). No still can show this."),
 ("the tearing picture probably hides much of it (guess).", f"the tearing picture probably hides much of it (guess; {p('109')})."),
 ("One player read it as the child's tears (2016) |", "One player read it as the child's tears (2016). No still caught it |"),
 ("| colour drains, then white |", f"| colour drains, then white. {p('026','048')} |"),
 ("| small white points that give the fog depth |", f"| small white points that give the fog depth. {p('061')} |"),
 ("| flashes through the windows, then thunder |", "| flashes through the windows, then thunder. No still caught a flash |"),
 ("flakes in the light of the window |", f"flakes in the light of the window. {p('089','115')} |"),
 ("1. One simple room or path with a strong outline in the back: tower, crooked house, tall trunks, bookshelves.",
  f"1. One simple room or path with a strong outline in the back: tower ({p('046')}), crooked house ({p('103')}), tall trunks ({p('061')}), bookshelves ({p('068')})."),
 ("and separates foreground, middle and back.", f"and separates foreground, middle and back ({p('061','042','104')})."),
 ("a red chair in a swamp, a door at the end of a pier.", f"red velvet chairs grown into tree bark (Joystiq, below; no still shows one), a white veil like a doorway at the end of a pier ({p('070')})."),
 ("4. Two or three light points that lead the eye.", f"4. Two or three light points that lead the eye ({p('021','107','065')})."),
 ("5. Loose small things on the floor for the hands.", f"5. Loose small things on the floor for the hands ({p('022','074')})."),
 ("The house never really ends; it grows into the dream.", f"The house never really ends; it grows into the dream ({p('056','065','107')})."),
 ("- **Safe:** warm, sharp, much to touch, sun from the side.", f"- **Safe:** warm, sharp, much to touch, sun from the side ({p('005','096')})."),
 ("- **Curious:** one glow in the dark with a shape around it.", f"- **Curious:** one glow in the dark with a shape around it ({p('043','053')})."),
 ("- **Threat:** outlines only, black in front, no colour in the middle.", f"- **Threat:** outlines only, black in front, no colour in the middle ({p('042','108')})."),
 ("That is clever and cheap, and it saves a detailed model.", f"That is clever and cheap, and it saves a detailed model ({p('066','080')})."),
 ("After three hours full of things, nothing is left.", f"After three hours full of things, nothing is left ({p('084','085')})."),
 ("- **Hope:** a line of light under a door.", f"- **Hope:** a line of light under a door ({p('088')})."),
 ("| only the simple FXAA |", f"| only the simple FXAA ({p('117')}) |"),
 ("(\"Textures are often quite muddy\", GameSpew).", f"(\"Textures are often quite muddy\", GameSpew; {p('062','032')})."),
 ("2. The mother's face and arms.", f"2. The mother's smooth doll face and stiffly held arms ({p('094','015')})."),
 ("3. Clothes piles, coats and curtains as one lump.", f"3. Clothes piles, coats and curtains as one lump (a coat: {p('098')}; bedding: {p('023')})."),
 ("parts vanish at the picture edge (Gaming Age; many players).", f"parts vanish at the picture edge (Gaming Age; many players). Floating: {p('074','031')}; the other two no still can show."),
 ("Teddy's glow hardly lights the room.", f"Teddy's glow hardly lights the room ({p('101')})."),
 ("6. Very strong blur and dark corners that cannot be fully switched off.", f"6. Very strong blur and dark corners ({p('020','066')}); of these only depth of field has a switch ({p('117')})."),
 ("looked the same\" (player, 2015).", f"looked the same\" (player, 2015). Trunks: {p('061','065')}; tiles: {p('068')}."),
 ("8. Windows and doors that are only painted on.", "8. Windows that are only painted on: one player (2019) found one that is mere surface, nothing can be thrown through it. No picture: which window he means could not be told."),
])

# which list and table lines of sections 2-10 and 12 still name no picture
t = open(base + "04-art-and-look.md", encoding="utf-8").read()
sec = ""
for i, line in enumerate(t.splitlines(), 1):
    m = re.match(r"## (\d+)\.", line)
    if m:
        sec = int(m.group(1))
        continue
    if sec and (2 <= sec <= 10 or sec == 12) and re.match(r"(- |\d+\. |\| (?!-)(?!Point|Place|Figure|Effect))", line) and not re.search(r"\d{3}-[a-z0-9-]+\.jpg", line):
        print(i, line[:110])
