import glob
def load(n):
    p=glob.glob(n+'-*.md')[0]; return p, open(p,encoding='utf-8',newline='').read()
def save(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
p,t=load('07')
t=rep(t,'tab "Parts: 190 $" with what the customer pays; PC status | `041` |','tab "Parts: 190 $" with the price of the parts fitted so far, which goes on the bill (0 at the start of a job); PC status | `041`, `100-five-work-modes-and-job-panel.jpg` |')
t=rep(t,'| Mode bar | bottom middle | the five modes with their keys | `006` |','| Mode bar | bottom middle | the five modes with their keys: 1 install, 2 remove, 3 cable, 4 tubes (greyed when it cannot be used), P power | `006`, `100` |')
t=rep(t,'| Leave button | top left |','| IT Expansion: its own plate | top right | XP bar, level, a face for the mood, money | `094-it-expansion-welcome-mail.jpg` |\n| Leave button | top left |')
t=rep(t,'filters since 29 October 2020, price filters in the inventory since 25 November 2020 |','filters since 29 October 2020, price filters in the inventory since 25 November 2020; categories: processors, cooling, mainboards, memory, graphics cards, storage, power supplies, cables, cases, case fans, tools (`098-healer-mail-with-repair-rites.jpg`, Russian) |')
t=rep(t,'| sticks move a pointer; touch in the hand |','| sticks move a pointer; touch screen in handheld and tabletop play; 7.5 GB, nine languages (no Polish), also runs on Switch 2 (Nintendo store) |')
save(p,t)

p,t=load('00')
t=rep(t,'players run it on Linux and Steam Deck through Proton. TV Tropes','players run it on Linux and Steam Deck through Proton. The Switch version is 7.5 GB, plays on TV, on the table and in the hand with touch, has nine languages (no Polish) and also runs on Switch 2 (Nintendo store); the Xbox version is "Play Anywhere" (Xbox store). TV Tropes')
t=rep(t,'| Age rating | ESRB "Everyone"; Korea "all ages". PEGI: not found (looked at the PlayStation Store US page, PCGamingWiki, Wikipedia) | PlayStation Store; Nintendo World Report; Namuwiki |','| Age rating | ESRB "Everyone"; 3+ in the Xbox store; Korea "all ages". PEGI: no number found in the text of the PlayStation UK, Xbox and Nintendo store pages, PCGamingWiki or Wikipedia | PlayStation Store; Xbox store; Nintendo World Report; Namuwiki |')
save(p,t)
print('ok')
