import io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
G='D:/Omar Games/games/001-supermarket-simulator/'
E={}
def r(f,old,new,n=1): E.setdefault(f,[]).append((old,new,n))
r('01-gameplay.md','''adds that one can now shout "I want my money back" and it works (P156, translated). Which key or click that is was not found in the patch notes or the saved guides.''',
'''says that now one can (P156, translated). It puts this as shouting "I want my money back", which may be its joke: whether the game has such a shout, and which key or click takes money back, was not found (see 12).''')
r('06-sound-and-music.md','''is not a customer's line but the player's own shout to get wrong change back; see 01, section 8.)''',
'''is not a customer's line: the reviewer means that wrong change can now be taken back. Whether the player really has such a shout was not found; see 01, section 8.)''')
r('06-sound-and-music.md','''Few reviews name it, but one calls it maddening:''','''Few reviews name it, but two call it maddening (P902, N955):''')
r('02-content.md','''- **Buying prices climb with level, but unevenly and far less steeply than licence prices.** The mean starting price per piece is about 3.7 $ up to licence 9 and about 5.9 $ for licences 20 to 29 (own count from the table). Cheap goods still arrive late (a chocolate bar at 1.39 $ in licence 28), dear ones early (dishwasher tablets at 13.25 $ in licence 5), and licences 25 and 28 (22,000 $ each) hold cakes bought at about 24 $.''',
'''- **Buying prices rise at first, then stop rising.** Mean starting price per piece, fruit sold by weight left out: about 3.0 $ for the start goods and licences 1 to 9, 6.3 $ for 10 to 19 and 6.0 $ for 20 to 29 (medians 2.5, 5.0 and 3.5 $; own count from the table). So late goods are no dearer than middle ones: dishwasher tablets cost 13.25 $ already in licence 5, a chocolate bar 1.39 $ as late as licence 28, and licences 25 and 28 (22,000 $ each) mix cakes at about 24 $ with goods under 1.40 $.''')
r('03-progression-and-economy.md','''| about level 20 to 26 | about 40 (2024) |''','''| about level 20 to 26 | about 40 (early 2024 build) |''')
r('03-progression-and-economy.md','''| N338, N328, N569, P86 |''','''| N338, N328, N569; P86 (April 2024, edited save: 125 customers, over 13,000) |''')
r('03-progression-and-economy.md','''The base price is called fair by most (Vaporlens: "10 to 15 $"). The packs are the opposite:''',
'''A machine digest of the reviews (Vaporlens) finds the full price of about 20 $ too high and puts a fair price at 10 to 15 $. Of the packs the complaint is:''')
r('07-controls-and-interface.md','''most pictures (not `011-early''','''most pictures (for example not `011-early''',2)
r('08-what-players-liked.md','''the bat draws little complaint (two of 1,098 negative reviews, N345 and N489), but ours can do without hitting people.''',
'''only two of 1,098 negative reviews object to hitting people as such (N345, N489) and two more dislike having to beat shoplifters as a chore (N343, N519), but ours can do without hitting people.''')
r('08-what-players-liked.md','''- **How often:** about 35 of 998, but these are among the funniest and most shared texts.''','''- **How often:** about 35 of 998.''')
r('12-sources.md','''| dotesports.com | refused programs (403); not gone round |''','''| dotesports.com | refused programs (403); not gone round |
| destructoid.com; primagames.com (where a pcinvasion.com address leads) | refused programs (403); page not found (404), 2026-12-25; both tried for how to take wrong change back |''')
r('12-sources.md','''- Exact prices of some shop sections''','''- Which key or click takes wrongly given change back, and whether there is a shout for it: patch notes, saved guides, PCGamingWiki's pictures and one web search (2026-12-25); the Steam discussions that search listed were not read (our limit there was used).
- Exact prices of some shop sections''')
bad=0; out={}
for f,l in E.items():
    t=open(G+f,encoding='utf-8',newline='').read()
    crlf='\r\n' in t
    for old,new,n in l:
        if crlf: old=old.replace('\n','\r\n'); new=new.replace('\n','\r\n')
        c=t.count(old)
        if c!=n: print('PROBLEM',f,c,old[:90]); bad+=1; continue
        t=t.replace(old,new)
    out[f]=t
if bad: sys.exit('nothing written: %d problems'%bad)
for f,t in out.items(): open(G+f,'w',encoding='utf-8',newline='').write(t)
print('written',len(out))
