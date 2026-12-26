import sys
p=sys.argv[1]
s=open(p,encoding='utf-8',newline='').read()
i=s.index("Figures, on the coordinator's word:")
new='Figures, on the coordinator\'s word: the "how often" figures of 08 and 09 were tested with `gm reviews`, mostly by reading hits; changed ones say how they were counted. 09: happy "wait for a sale" 138 is about 50 (also in 03); happy "short" 235 is now 150 to 230, estimated; happy "boring or repetitive" 36 is about 20; multiplayer wishes 12 are about 8; points 7 and 10 to 15 give the reviews found again ("at least"); goat wording softened. 08: story 165 is about 115 or more (also in 05), guns 111 about 80, easy 100% 114 about 60 (also in 03), neck 56 is 48, stress relief 37 about 30, kind to weak 13 about 10, music 34 is 30, turning people 23 is 18, children 25 is 15, Cowthello 16 is 17. Held: humour, destruction, secrets, meme and the other 09 figures. The boss, police and koala shares in 08 point 7 are keyword hits, not read.\n'
s=s[:i]+new
open(p,'w',encoding='utf-8',newline='').write(s)
