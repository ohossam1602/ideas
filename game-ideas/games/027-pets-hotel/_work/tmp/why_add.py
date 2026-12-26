import io, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
W = {
'08-what-players-liked.md': {
7: "people want different amounts of pressure: some only decorate or keep a few cats, others want a test. One player found that in the sandbox nothing feels like it matters, so the choice has to reach from calm to tense (guess).",
8: "a child gets the petting and the duty of care without the real mess: one player writes that children who want a pet can learn here how to look after one, without hair and cleaning at home.",
10: "beginners get going quickly: a Chinese player says that it covers nearly the whole game step by step through the uncle's calls, so that afterwards you can simply play on your own.",
11: "it gives the closeness of a pet without the care it costs in real life or the fear of losing it; one player who had lost a pet says that it fills that gap.",
12: "typing and booking make players feel that they run a real hotel; one writes that it makes the game far more involved and real.",
14: "the mishaps mostly look silly and cost little, and someone with many hours already likes the game enough to laugh at its faults (guess).",
},
'09-what-players-disliked.md': {
4: "every job means waiting while the animal gets into place and the action plays, but needs and phone don't wait: players say that with many animals there is no time left to look after them all.",
5: "players like the idea and wanted to see it finished; some feel that the company moved on to new games instead of mending this one.",
7: "the same few guests and requests soon come round again, so the game feels repetitive, and players who love animals want new ones to look after.",
8: "building is where players want to take their time, but the clock, the phone and doors that stay shut keep breaking in; one calls leaving build mode just to open a door a huge waste of time.",
9: "the player loses through a fault that is not theirs: while the stuck specialist holds the pet nobody can feed it, the service is not done and the guest ends the day unhappy.",
10: "they weigh the price against a game that soon repeats itself and still has many faults; one finds it very repetitive and clunky for 17 dollars.",
12: "the game asks you to grow the hotel, and growing is exactly what makes it stutter, so the most devoted builders are hit hardest.",
13: "the challenges are the nearest thing to a career and they begin in a crisis, with animals already in a bad state, so players fail before they know the house; bugs then make some goals impossible.",
15: "players grow fond of guests that always go home again, want to share the hotel with a friend or a child, and want something to break the daily round.",
17: "the cut comes in the middle of a job and takes it out of your hands; players want to finish what they are doing.",
18: "the flashes are a health risk for people with epilepsy and the lamps hurt some eyes; with no switch and no dimmer one player simply leaves the lamps out.",
19: "hours of building and care are gone at once, with no cloud copy to fall back on; one player left for two years over it and found the fault still unmended.",
20: "the pets are meant to feel warm and cosy, and empty faces, stiff movement and dull colours work against that (guess); one player finds the colours subdued or dirty.",
},
}
for f, pts in W.items():
    p = os.path.join(BASE, f)
    raw = io.open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in raw
    L = raw.replace('\r\n', '\n').split('\n')
    done = 0
    for n, why in pts.items():
        s = [i for i, x in enumerate(L) if re.match(r'### %d\. ' % n, x)]
        if len(s) != 1:
            print('PROBLEM', f, n, len(s)); continue
        e = next((i for i in range(s[0] + 1, len(L)) if L[i].startswith('#') or L[i].startswith('---')), len(L))
        sec = range(s[0] + 1, e)
        if any(L[i].startswith('- **Why:**') for i in sec):
            print('has why', f, n); continue
        at = next((i for i in sec if L[i].startswith('- **How often:**')), None)
        if at is None:
            at = next(i for i in sec if L[i].startswith('- **What exactly:**'))
        L.insert(at + 1, '- **Why:** ' + why)
        done += 1
    t = '\n'.join(L)
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
    print(f, done, 'added')
