import io
base='D:/Omar Games/games/019-aquarist/'
def mend(f,pairs):
    p=base+f; s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1,(f,old[:60])
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
mend('08-what-players-liked.md',[
 ('| Tech-Gaming (Xbox, 70) | the turn from calm design to small business; easy jazz; low price |',
  '| Tech-Gaming (Xbox, 70) | the turn from calm design to small business; easy jazz; low price; scraping algae compared with PowerWash Simulator, a swampy tank turns clear wipe by wipe |\n| Movies Games and Tech (PC, 9 of 10) | a lot of content, money that flows back into the next tank, "addictive" loop; good with a podcast |\n| Movies Games and Tech (Xbox, 6 of 10) | the exhibition part is calm and free of the clock; many fish to choose from |')])
mend('09-what-players-disliked.md',[
 ('| GameGrin | 6.5 | looks, saxophone, handling |',
  '| GameGrin | 6.5 | looks, saxophone, handling |\n| Tech-Gaming (Xbox) | 70 of 100 | things are badly highlighted, so you sell equipment when you meant to set it; handling is unwieldy |\n| Movies Games and Tech (Xbox) | 6 of 10 | clumsy controls, cursor too inexact, too little time before opening, repetitive, lift music |\n| Movies Games and Tech (PC) | 9 of 10 | even this friendly test: long walks for small tasks, fish taken out one at a time, no word on who fights whom, very uneven loudness |')])
mend('06-sound-and-music.md',[
 ('| Change of place | sometimes far too loud until March 2024 |',
  '| Change of place | sometimes far too loud until March 2024 |\n| Picking up and setting down a whole tank | very loud: "Keep sound down when picking and putting down aquariums" (Movies Games and Tech, PC test, April 2024) |')])
