import io
p="01-gameplay.md"
s=io.open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,("count",a[:60],s.count(a))
    s=s.replace(a,b)
rep("Damage that you cause yourself while searching is not counted against the driver, but wrecking the car of an honest person costs you money (GamesCreed).",
"Damage that you cause yourself while searching is not counted against the driver, but wrecking the car of an honest person costs you money (GamesCreed).\n\n**Weight.** With the vehicle card (day 13) the car also has to be weighed on the truck scale of the post: what it weighs must not be above the highest allowed weight on the card (Thumb Culture; vgtimes). A patch of 19 June 2024 (10.4.9) took away a delay in showing the number, made the scale switch itself off after a few seconds, and stopped the driver's getting out from changing the reading (Steam news).")
rep("A lorry parked across the exit stops them without a chase; this player trick is allowed (`005-post-overview-with-van-as-road-block.jpg`).",
"A lorry parked across the exit stops them without a chase; this player trick is allowed (`005-post-overview-with-van-as-road-block.jpg`). After you have caught a runner on the road you have six minutes to drive back to the post, and road ambushes can stop you on the way (the timer waits during the fight; player's guide 2949105071).")
rep("They want to free prisoners. You may drive through; the car takes damage.",
"They want to free prisoners. You may drive through; the car takes damage. Beating one off pays 70 dollars, more than the 50 a repair costs (player's guide 2949105071).")
rep("Fallen men are back after the raid, but it costs money (Sector.sk).",
"Fallen men are back after the raid, but it costs money (Sector.sk). In the campaign a guard upgraded to level 2 gets a submachine gun and costs twice the wage, level 3 three times the wage (player's guide, March 2023).")
rep("- Keys for engine, lights, siren, camera. One map with a ring road and dirt tracks; a trip takes one to three minutes (guess from the map and player reports).",
"- Keys for engine, lights, siren, camera. One map with a ring road and dirt tracks; a trip takes one to three minutes (guess from the map and player reports). Jumping to places already visited (fast travel) came with Inspector Mode in October 2023 and reached the campaign on 14 December 2023 (Steam news).")
rep("Weather changes between clear, cloudy and foggy and does not change the rules.",
"Weather changes between clear, cloudy and foggy and does not change the rules; the makers reworked it in October 2023 (Steam news).")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
