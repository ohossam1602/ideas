# -*- coding: utf-8 -*-
def fix(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert a in s,(p,a[:60])
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)

fix('09-what-players-disliked.md',[
('a new area unlocks however badly you do; after a while the hospital plays itself.','one star is enough to unlock the next hospital, and going bankrupt only means starting that hospital again (TheGamer); after a while the hospital plays itself.'),
('- **Quotes:** N238 and other Turkish reviews ask for Turkish; French, Spanish and Brazilian players ask for captions or voices in their language.',
 '- **Quotes:** "siento que me pierdo parte de la experiencia" (P369; translated: I feel I am missing part of the experience) "TÜRKÇE DİL DESTEĞİ İSTİYORUZ" (N238; translated: we want Turkish language support) French and Brazilian players ask for captions or voices too.'),
('at launch no sandbox and no way to copy rooms (both came later: sandbox free in late 2018, templates 30 July 2020).','at launch no sandbox and no way to copy rooms (both came later: copy and paste by patch in September 2018, a free sandbox on 29 October 2018, saved room templates on 30 July 2020).'),
])

s=open('09-what-players-disliked.md',encoding='utf-8').read()
marker='## Bugs, boredom, price, updates, quitting: the short answers'
new='''### 16. Music and sounds that wear thin

- **What exactly:** the laid-back jazz repeats over long sessions; one of the invented pop songs mocks traits of autistic people; healing and death pings cannot be switched off (see 15).
- **How often:** a small group (for example N1020, N1022, and the positive reviews P277, P346); the radio itself is mostly praised (08-4).
- **Why:** a level takes hours, and music written for a mood becomes wallpaper.
- **Quotes:** "The music got a bit samey after a while and I finally turned it off about 30 hours into the game" (P277) "Despite its cheerfully catchy melody, the song is terribly ableist in its mocking of specifically autistic traits." (P346)
- **Press:** Game Informer: the soundtrack is "incredibly upbeat but repetitive"; bit-tech: "scratchy elevator jazz that I found really grating".
- **For a new game:** more music than you think you need, a volume and a skip button for songs, and no joke that hits a real condition.

### 17. Chores that ask for clicks, not decisions

- **What exactly:** radiators and air conditioners placed room by room for every new building; epidemics that mean hunting infected people in a crowd; shooting monobeasts; whack-a-mole interruptions.
- **How often:** a few dozen; by word search 16 of 482 longer English negative reviews mention temperature or heating.
- **Why:** the right answer is obvious, so doing it is only work, and it gets bigger with the hospital.
- **Quotes:** "just an extra three clicks I have to perform every time I build a room" (N284) "In a big crowded hospital, you're playing Where's Wally in the middle of your game." (N259) "Most of the time spent in game is dedicated to playing whack-a-mole with outbreaks, mishaps, and monobrows." (N762)
- **Press:** PC Gamer found earthquakes and lightning barely noticeable; GamesRadar liked the added complications.
- **For a new game:** let heating and cleaning be solved once per building (a system, not an object per room); make crises a decision with a clear cost, not a hunt.

## How the mood changed (positive share of Steam reviews by month)

| Month | Positive / negative | Share | What the source material shows |
|---|---|---|---|
| Aug 2018 (launch, last days) | 1,119 / 164 | 87% | nostalgia and first delight |
| Sep 2018 | 1,497 / 441 | 77% | bugs and stuck people, GP queues, no sandbox, no room copy, Denuvo |
| Oct 2018 | 162 / 41 | 79% | the same |
| Nov 2018 | 714 / 19 | 97% | after the sandbox update and the autumn sales (link is a guess) |
| Dec 2018 | 217 / 40 | 84% | reason not found |
| Jun / Jul 2019 | 1,500 / 24 and 1,368 / 54 | 98% / 96% | Steam summer sale with free barbecue items (link is a guess) |
| Jun 2021 | 625 / 70 | 89% | a 75% sale; the usual complaints, no special cause found |
| Aug 2024 | 137 / 21 | 86% | the usual complaints, no special cause found |

Source: Steam review counts per month, read 2026-12-25. Several launch complaints were later answered: room copy (September 2018), sandbox (October 2018), room templates (July 2020); Denuvo was removed with version 1.02 in the first week of September 2018 (a reviewer's update, N22).

'''
assert marker in s
s=s.replace(marker,new+marker)
open('09-what-players-disliked.md','w',encoding='utf-8',newline='\n').write(s)

fix('08-what-players-liked.md',[
('- **Press:** Nintendo World Report: "make every new hospital a puzzle in and of itself"; PCWorld likes the depth under the jokes.','- **Press:** Nintendo World Report: the goals "make every new hospital a puzzle in and of itself".'),
('(no score in our notes)','(no score on the saved page)'),
('- **Press:** nearly every review opens with Theme Hospital.','- **Press:** every press review of the base game that we read brings up Theme Hospital.'),
('(bit-tech found the elevator jazz grating: see 09.)','(bit-tech found the elevator jazz grating: see 09-16.)'),
('(one song was criticised for it, 09)','(one song was criticised for it, 09-16)'),
])

fix('10-similar-games.md',[
('- A level could be lost, by debt or by too many deaths. In Two Point Hospital the next hospital unlocks anyway, or the area is simply started again.',
 '- A level could be lost, by debt or by too many deaths. In Two Point Hospital deaths do not end a level; a bankrupt player starts that hospital again (TheGamer), and one star is enough to open the next one.'),
('- TheGamer still ranks it first of the three Two Point games and Hospital last: after two or three hours of Hospital "you\'ll have seen every gameplay element that you\'ll be dealing with".\n',
 '- Looser: Hospital is "far more directed" (Shacknews, 15 Jul 2026), and some players prefer that clear goal to the free sequels (P976, P996).\n\nTheGamer ranks Museum first of the three Two Point games and Hospital last: after two or three hours of Hospital "you\'ll have seen every gameplay element that you\'ll be dealing with".\n'),
('- The things you place have conflicting needs, so placement needs thought, where Two Point Hospital rooms accept any object anywhere.',
 '- The things you place have conflicting needs, so placement needs thought; in Two Point Hospital an object mostly needs only free squares and adds to a number.'),
('- An old interface and a small audience; no medical focus.','- A small audience (about 110,000 sold) and it is not a hospital game.'),
])
print('done')
