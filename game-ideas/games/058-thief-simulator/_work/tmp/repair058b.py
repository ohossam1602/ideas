import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
bad = []
def sub(name, pairs):
    p = os.path.join(ROOT, name)
    t = io.open(p, encoding="utf-8", newline="").read()
    for a, b in pairs:
        if t.count(a) != 1:
            bad.append(f"{name}: {t.count(a)} x {a[:60]!r}"); continue
        t = t.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="").write(t)

sub("05-story-and-characters.md", [
    ("From here each call is a shopping order | review, Feb 2024 |",
     "From here each call is a shopping order | review, Feb 2024 (each call an order); the laptop and its price: 02, section 10, task 20, and 03, section 3 |"),
    ("| Wikipedia; reviews, Sep and Nov 2026 |",
     "| Wikipedia; reviews, Sep and Nov 2026; for the name Vinny's house: reviews, Jan 2023 and Aug 2026 |"),
])
sub("04-art-and-look.md", [
    ("| **Vinny** | A voice with a text box, no face (`028-hideout-with-vinny-text.jpg`) | none |",
     "| **Vinny** | For most of the game a voice with a text box (`028-hideout-with-vinny-text.jpg`); at the end a figure at house 304 (reviews, Jan 2023 and Dec 2026). No source we read describes his looks | Not described |"),
    ("| Poor | Seen from outside: pale grey boards, a white board fence, a low roof (none of our pictures is cited for a poor room) | `010-house-109-first-job.jpg` |",
     "| Poor | Outside: pale grey boards, a white board fence, a low roof (109). Inside: a mottled wall, a bare plank floor, plain painted cupboards (110) | `010-house-109-first-job.jpg`, `055-teapot-in-the-dark-110.jpg` |"),
    ("5 GB. Even so, a player reports the frame rate collapsing on Industrial St (review, Apr 2023) |",
     "5 GB. A player with a modest PC reports that the frame rate collapsed once he reached Industrial St (review, Apr 2023) |"),
])
sub("01-gameplay.md", [
    ("The designers use this as a scale: first empty houses,", "Our reading of the house list is that it forms a rough scale: first empty houses,"),
    ("at last four armed people who are always there (304).", "at last four armed people who are always there (304). House 101 breaks the scale: it is empty for seven hours, but everything there is electric and one resident is armed."),
])
sub("09-what-players-disliked.md", [
    ("(reviews, Dec 2018, Jan 2020, Apr 2022).", "(reviews, Dec 2018, Jan 2020 and Apr 2022, the last two from players who recommend the game)."),
    ("(Oct 2023; also Jul and Dec 2026).", "(Oct 2023; also Dec 2026, and Jul 2026 in a positive review)."),
    ("(reviews, Nov 2018, Dec 2018, Apr 2019).", "(reviews, Nov 2018 and Dec 2018, and a positive one of Apr 2019)."),
    ("\"The carrying capacity is way too low\" (Nov 2026; also Jun 2025 and Aug 2026).", "\"The carrying capacity is way too low\" (from a positive review, Nov 2026; also Jun 2025, positive too, and Aug 2026)."),
    ("**Why.** A patch lands on an old game and on running saves, and players", "**Why.** A patch lands on an old game and on running saves (guess), and players"),
])
sub("02-content.md", [
    ("- Prices of the add-on tools; layout plans of the houses; name of 308.",
     "- Prices of the add-on tools; layout plans of the houses; name of 308.\n- The Prison Simulator crossover mission of Nov 2021: the makers' account of how it starts and what it pays (looked in the patch notes, the collected reviews, the saved pages and one web search)."),
])
print("problems:", bad)
