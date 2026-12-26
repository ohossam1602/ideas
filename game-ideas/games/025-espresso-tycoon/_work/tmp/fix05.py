p='05-story-and-characters.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('"The story is funny and informative" (player, translated spelling unchanged); several call the campaign varied because each place brings something new. P-reviews praising the campaign almost always praise it as a tutorial, not as a tale.',
  '"The story is funny and informative" (player); several call the campaign varied because each place brings something new. Praise for the campaign is mostly praise for how it teaches, not for its tale (estimate from reading the reviews).')
r('| Rachel | A barista to be hired in New York | Skill values like any employee |','| Rachel | The first barista to be hired, in New York | Habits of her own: not found |')
r('| Loading screen |','| Loading screen |') 
r('| 8 sockets | Two floors, sockets and Wi-Fi |','| 8 sockets | Two floors, sockets and Wi-Fi |') if False else None
r('4 air conditioners, 5 golden beans, rating 200, pay off the loan | Heat, ice cream, cold brew |','4 air conditioners, 5 golden beans, rating 200, pay off a $1500 loan | Great heat; one of the largest cafes |')
r('$1200 in cash, 3 awareness billboards, pay off the loan |','$1200 in cash, 3 awareness billboards, pay off a $500 loan |')
r('15 customers in the shop, 5 golden beans, last-day profit of at least $1000, 8 sockets | Two floors, sockets and Wi-Fi |','15 customers in the shop at once, 5 golden beans, last-day profit of at least $1000, 8 sockets | Two floors, sockets and Wi-Fi, Techies |')
r('Missions 1 to 9 have no time limit (card line "TIME LEFT: UNLIMITED" on mission 1).','Missions 1 to 9 have no time limit (the card of mission 1 reads "TIME LEFT: UNLIMITED"); only Tokyo has a clock. Seniors appear by mission 3 at the latest (guess: in New York).')
r('Friends (New York, the barista, the line "It\'s London, Baby!" in the London news post), Dana Mulder.','Friends (New York, the barista, and in the London news post the line "It\'s London, Baby!", which the post credits only to a TV show), Dana Mulder.')
r('a Paris chalk board that advertises a mega burger.','a Paris chalk board with a joke menu (`029-paris-street-evening.jpg`).')
r("The theme is a young person's escape from office work","The theme is an escape from office work")
open(p,'w',encoding='utf-8').write(s)
