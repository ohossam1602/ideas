import re,sys
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
cm=open(G+'_work/counts.md').read()
F8={1:"Build and test the threshold (storm, door, stillness) before anything else (11, *Keep*).",
2:"Few colours, much care for the light of each hour, the sky before the props (11, *Keep*).",
3:"After each death show how it came (11, improvement 15).",
4:"Record real wind, snow at three temperatures and old houses; music only at sunrise, on finding, and at the end of a run.",
5:"Alone among traces that answer: a letter, the lamps of others, a dog (11, fresh idea 1 and improvement 25).",
6:"Small finished additions, told only once they are there (11, improvement 29).",
7:"The diary writes itself (11, improvement 33).",
8:"One valley, twenty places that can be told apart in fog, other finds in each run (11, *Keep*).",
9:"People with a house, a habit and a wound are worth more than a plot (11, improvement 18).",
10:"Let two people who winter outdoors play the first version and strike what makes them laugh. Say openly that the game is no survival course.",
11:"Hold to it to the last hour (11, improvements 7 and 20). Episode Five gave it up for armed convicts and was punished for it (09, point 7).",
12:"A winter that ends, and a reason to begin another (11, improvement 1).",
13:"Never show the animal first: track, sound, silence of the birds, then a shape (11, improvement 7).",
14:"Evenings by the stove as part of the play, and a winter without beasts under its own name (11, improvements 2 and 31).",
15:"Few kinds of things, each needed for at least two purposes, and never enough for both.",
16:"Weather with signs one can learn (11, improvement 3 and fresh idea 5).",
17:"One fair low price that stays (11, improvement 29).",
18:"A dozen things, each with its evening and its effect (11, improvement 12).",
19:"Levels named after a kind of winter, and own rules that count for feats (11, improvement 31).",
20:"Explain by things, not by text: a dead man's camp with a wind wall says where to build a fire (11, improvement 22).",
21:"Fix the weakest machine on the first day and test on it each week (11, *Keep*).",
22:"One mode only: the winter that writes its own story (11, *Drop*).",
23:"Large type, one-handed keys, no fast tapping, a pause at any time (11, improvement 27).",
24:"Ten small truths that can be used, before a hundred that can only be looked at (11, improvement 5).",
25:"Five short winters with one task each (11, improvement 32).",
26:"If anything is ever sold later: new land, not tools that the base game lacks (11, improvement 29)."}
F9={1:"Ship the story whole or leave it out, and name no date before the thing is in testing (11, improvements 1 and 29).",
2:"Let the winter tell the story, with no rescue against the clock (11, improvement 18).",
3:"Three rotating saves, an \"I am stuck\" button, a box for lost things (11, improvement 16), and a test of each release in every language of Windows.",
4:"One open page a month, and bans for insults only (11, improvement 30).",
5:"No paid part before everything sold is delivered (11, improvement 29).",
6:"A guest of winter every ten days, and dull days told in two minutes (11, improvements 3 and 2).",
7:"The last week asks for what was learned, with the player's own kit (11, improvement 20).",
8:"An end one can reach (11, improvement 1).",
9:"Paths that grow under the feet, a sledge from day two (11, improvements 5 and 6).",
10:"One wolf that can be read, and a fight decided by what was prepared (11, improvements 7 and 8).",
11:"Each task changes the place, and nobody asks for the same thing twice (11, improvement 17).",
12:"The ten things testers try first are allowed, badly (11, improvement 9).",
13:"One price from the first day to the last (11, improvement 29).",
14:"A running game keeps the rules it began with (11, improvement 28).",
15:"Three chances, each with a scar and a lesson; the first hour can't kill (11, improvement 15).",
16:"Not a word about a second game before the first is whole (11, improvement 29).",
17:"No scene over ninety seconds, and each can be skipped (11, improvement 19).",
18:"Two meals and one warm drink a day, each an event (11, improvement 4).",
19:"One key that steps over, climbs up and lets down (11, improvement 10).",
20:"The hands at work for a few seconds instead of a ring (11, improvement 11).",
21:"Repair instead of build: each piece of the found house is felt (11, improvement 12).",
22:"Mouse and pad get screens of their own; compass and map marks are switches (11, improvements 24 and 23).",
23:"The first screen belongs to the game (11, improvement 30).",
24:"A first day with somebody, and a map that fills by itself (11, improvements 22 and 23).",
25:"No run is ever wiped (11, improvement 28).",
26:"An illness comes from a decision and is seen beforehand; a light in the valley drives people out, not a fever (11, improvement 14).",
27:"Only what wears, wears (11, improvement 13).",
28:"Keep the loneliness that others praise (08, point 5) and add a dog (11, improvement 25). Six reviews ask for just that (P31, P187, P190, P193, P428, P616)."}
drop={'08':[3,12,17],'09':[15,16,17,18,19,20,21,24,26,27]}
for a,f,FO in(('08','08-what-players-liked.md',F8),('09','09-what-players-disliked.md',F9)):
    t=open(G+f).read()
    parts=re.split(r'(?=\n### \d+\. )|(?=\n## )',t); out=[]
    for p in parts:
        m=re.match(r'\n### (\d+)\. ',p)
        if m:
            i=int(m[1]); n=len(re.findall(r'\*\*For our game\.\*\*',p)); assert n==1,(a,i,n)
            p=re.sub(r'\*\*For our game\.\*\*[^\n]*',lambda _:'**For our game.** '+FO[i],p)
            if i in drop[a]:
                p,k=re.subn(r'\*\*When\.\*\*[^\n]*\n\n','',p); assert k==1,(a,i)
        out.append(p)
    t=''.join(out)
    # grid early/after
    k='N' if a=='09' else 'P'
    sec=re.search(r'\n## First written before.*?(?=\n## )',cm,re.S)[0]
    tab=[b for b in re.findall(r'(?:\n\|[^\n]*)+',sec) if b.strip().startswith(f'| {k} |') and f'| {a}-1 ' in b][0].strip().split('\n')
    o=[tab[0].replace(f'| {k} |','| Point |').replace('early access (','before 1 August 2017 (').replace('after (','since (')]+[tab[1]]
    for l in tab[2:]:
        m=re.match(rf'\| {a}-(\d+) ([^|]*?) \| (.*) \|$',l); o.append(f'| {m[1]}. {m[2]} | '+' | '.join(re.search(r'\((\d+ %)\)',c)[1] for c in m[3].split(' | '))+' |')
    t,k2=re.subn(r'\n## Early access against after\n\n(\|[^\n]*\n)+','\n## Early access against after (by the date of first writing)\n\n'+'\n'.join(o)+'\n',t); assert k2==1
    open(G+f,'w').write(t)
