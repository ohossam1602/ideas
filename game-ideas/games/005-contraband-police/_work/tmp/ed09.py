import io
p="09-what-players-disliked.md"
s=io.open(p,encoding="utf-8").read()
a='- **Quotes:** "your tools break after 5 uses" (N546).\n'
assert s.count(a)==1
s=s.replace(a,a+"- **Why it stings:** by one player's numbers the dearest knife costs about 8 times the cheapest (100 against 12) and lasts only 1.6 times as long (40 against 25; Steam guide 2949105071), so buying better does not end the trips. A critical player felt it: a 100-dollar knife lasted a couple of vehicles (P121).\n")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
