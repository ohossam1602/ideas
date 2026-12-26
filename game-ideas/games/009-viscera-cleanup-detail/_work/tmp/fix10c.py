p='../10-similar-games.md'
s=open(p,encoding='utf-8').read()
def block(title, newlines):
    global s
    a=s.index(title); b=s.find('\n### ',a+5)
    if b==-1: b=len(s)
    seg=s[a:b]
    lines=seg.split('\n')
    for i,l in enumerate(lines):
        for key,new in newlines.items():
            if l.startswith(key): lines[i]=key+' '+new
    s=s[:a]+'\n'.join(lines)+s[b:]
B,W,L='- **Better:**','- **Worse:**','- **Worth learning:**'
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
block('### 1. Crime Scene Cleaner',{W:'single-player only, so the strongest side of VCD (friends) is missing; more expensive; less room for nonsense.'})
block('### 3. House Flipper',{B:'work comes as job offers with clear tasks (clean, paint, install, furnish), pays money and builds tool experience that buys upgrades; afterwards you may decorate, so clean is not the end but a beginning. Part 2 adds building from scratch, designs shared through mod.io and co-op for up to four as a free add-on across PC and consoles (store pages).',
    W:'dirt is only one errand among many; little humour and no danger (my judgement).'})
block('### 5. Hardspace',{B:'zero-g salvage with a cutter and a grapple, where every ship is a puzzle (store page); real dangers to learn (pressure, fuel, electricity, radiation); upgrades; a story mode and free play apart. One VCD player praises its shifts of 15 minutes against levels of 90 (N746).'})
block('### 6. R.E.P.O.',{B:'carrying as the heart of the game: from heavy pianos to fragile ceramics, moved with teamwork to safety, with voices heard by distance; 21 languages, up to six players (store page).'})
block('### 7. Lethal Company',{B:'a heartless employer told in a few dry lines and one number (the profit quota); one friend can stay at the ship and guide the others by radar and terminal; a ship to decorate; won the Steam Award "Better With Friends".',
    W:'a missed quota hangs over every trip (the page warns never to miss it), monsters make calm impossible; English only.'})
block('### 8. Unpacking',{B:'no timers, meters or score, and still a story of one person\'s life told by the things that move with her from home to home, and those left behind; quiet tasks such as stacking plates and hanging towels (store page).',
    W:'little to play a second time, no friends, nothing funny happens by accident (my judgement).',
    L:'objects tell more than notes, and a game can stay quiet and still be read.'})
block('### 9. Serial Cleaner',{B:'removing bodies and blood while police patrol; a 1970s look; twenty contracts and challenges with leaderboards (store page).',
    W:'middling press (Metacritic 64); no calm and no pride in a clean place, because the job is to get out unseen.'})
block('### 10. Surgeon Simulator',{B:'bad hands are the whole joke and the game says so (Steam tag "Intentionally Awkward Controls"); failing is as funny as winning.'})
block('### 11. Moving Out',{B:'furniture moving for up to four on one couch, where arguing over how to carry a couch is the point; an assist mode lets anyone lower the difficulty (store page).',
    W:'no online co-op of its own (only Steam Remote Play); it pushes for fastest times; no traces to read.',
    L:'heavy things that call for two friends make them talk; help can be switched on without shame.'})
open(p,'w',encoding='utf-8',newline='\n').write(s)
