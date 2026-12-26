p='images/index.md'
s=open(p,encoding='utf-8').read().split('\n')
R={
'001':[("in a golden sunlit cafe that does not exist in the game","in an idealised golden, sunlit cafe"),
       ("the smooth machine-made look of Kim is what many players objected to,","the smooth machine-made look of Kim is what the most-voted negative reviews object to,")],
'004':[("Every mission asks for the thing it has just taught","The mission asks for the thing it has just taught")],
'007':[("The first threat (thieves) comes only after five quiet missions","Thieves arrive only in the sixth mission, after five without them")],
'009':[("The most talked-about place of the game: the guests look at fish, and the fish look at the guests","The view is the reward: the guests look at fish, and the fish look at the guests")],
'011':[("The only mission with a clock and the one that players complain about most","The only mission card with a time limit (the others say unlimited); players complain about it (09 point 12)")],
'023':[("dogs and a cat on the floor","small pets among the tables")],
'025':[("tables outside the glass, a train behind the windows, purple light","tables outside the glass, a pink tiled wall and the station arches behind, soft light"),
       ("small rising icons show that guests enjoy an object","small rising icons probably show what acts on a guest (guess)")],
'026':[("from the inside at sofa height, with a train passing behind the glass and yellow smile icons over the guests","from the inside at sofa height, with the lit station arches and a red neon pizza sign behind the glass and glowing yellow icons over the guests"),
       ("The moving train makes a small room feel large","A lit scene behind a glass wall makes a small room feel large")],
'036':[("The late map is much larger than the campaign shops, which is what players had asked for","The free map has the largest hall of the game (02); small shops are a common complaint (09 point 4)")],
'039':[("easy to solve, but players say it kills free creation","easy to solve, but some players say it kills free creation")],
'042':[("Drawing in the foam is the most shared part of the game","Drawing in the foam lets players put their own pictures on a cup")],
'046':[("names in red letters are not in stock","the special ingredients have their names in red")],
'047':[("allergens are shown but have no effect on guests","allergens are shown; no effect on guests was found")],
'061':[("One tick box removes a dull chore that demo players had complained about","One tick box removes a dull chore; demo players had asked for it")],
'065':[("The one drinking pose is good at eye level, but there are few others","A clear drinking pose reads well at eye level")],
'069':[("The best loved joke of the game: small, wordless, unexpected","A small, wordless, unexpected joke that players mention (N61, P574)")],
'070':[("Every cut-scene can be skipped and says that the game goes on afterwards","The cut-scene has a button to skip it and says that the game goes on afterwards")],
'075':[("the notes tell what is wrong but not where","the notes name each fault")],
'078':[("Dark rooms look elegant but hide the guests' icons","Dark floor and black leather look elegant; one white lamp and green palms keep the room readable")],
'079':[("\"The Jousting Bean\", a winner of the medieval contest:","\"The Jousting Bean\", a player's cafe posted for the medieval update:"),
       ("Update 15 (March 2025) gave more than 150 objects for one theme and a contest for the best shop","Update 15 (March 2025) was announced with over 150 items for one theme and came with a contest for the best shop")],
'085':[("The first Kim was made by hand in the style of the game; she was replaced by the machine-made portrait","The 2021 guide was a red-haired 3D figure; the released game has another face, made with AI")],
'091':[("The final game shows a table; the curve would be easier to read","The released game shows a four-day table (055); a curve would be easier to read")],
'101':[("The only place that is seen as a whole house;","The place is seen as a whole house;")],
'105':[("the most relaxing corner of the campaign places","a very restful corner")],
'106':[("Small icons tell what a guest enjoys at this moment, hearts tell what brings rating: feedback without a window","Icons over guests and hearts over furniture give feedback without opening a window (their exact meaning is a guess; the heart is also the rating sign)")],
}
done=0
for i,line in enumerate(s):
    n=line[2:5] if line.startswith('| ') else ''
    if n in R:
        for a,b in R[n]:
            assert line.count(a)==1,(n,a)
            line=line.replace(a,b); done+=1
        s[i]=line
open(p,'w',encoding='utf-8',newline='').write('\n'.join(s))
print(done, sum(len(v) for v in R.values()))
