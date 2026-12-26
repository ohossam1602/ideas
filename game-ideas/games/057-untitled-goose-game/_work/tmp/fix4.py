p='10-similar-games.md'
s=open(p,encoding='utf-8').read()
a='For scale: Untitled Goose Game has 95% positive of about 25,900 Steam reviews and Metacritic 79 on PC, 81 on Switch.'
assert s.count(a)==1
s=s.replace(a, a+'\n\n**What players themselves compare it with** (our word search over the 1,919 Steam reviews read, any language we could match): Neighbours from Hell 16 texts (10 of them unhappy ones, mostly "that did it better" or "reminds me of"), Goat Simulator 14, Hitman 9, Metal Gear 5, Big Walk 5 (all from 2026), silent-comedy and cartoon names such as Mr Bean, Wallace & Gromit and Looney Tunes 5, Overcooked or It Takes Two 4.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
