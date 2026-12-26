"""One mending pass after the advisor's list. Every old text must be found exactly once."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
BASE = Path(__file__).resolve().parents[2]

EDITS = {
    '00-overview.md': [
        ("better than 56 % of all games there", "in the 56th percentile of the games scored there"),
        ("In the US: PlayStation 20 March 2023,", "In the US: PlayStation 20 March 2023 (Deku Deals: 19 March),"),
        ("PC 29.99 USD, in sales 2.99 (often 90 % off).", "PC 29.99 USD, 2.99 in the sale on 2026-12-25 (90 % off)."),
        ("Worst months for new reviews: December 2025 (61 % positive), July 2023 (68 %, after patch 04 brought new bugs), November 2024 and July 2025 (70 % each) (Steam review history).",
         "Worst months for new reviews: December 2025 (62 % positive), July 2023 (69 %, after patch 04 brought new bugs), November 2024 and July 2025 (71 % each) (Steam's monthly history, which adds up to only 2,516 reviews, 81 % positive, not the 3,036 and 84 % of the total)."),
    ],
    '01-gameplay.md': [
        ("cook it well several times until the ring around it is full,", "cook it well several times until the bar of the dish is full,"),
    ],
    '02-content.md': [
        ("| 13 | Saltimbocca | Rocket salad | Lemon zucchini ribbons | Marinara | P |",
         "| 13 | Saltimbocca | Rocket salad | Lemon zucchini ribbons | Marinara | P A |"),
        ("On the Japanese dishes: tonkotsu is by its name a pork-bone broth, and gyoza, ramen and curry are often made with pork elsewhere. The game's own ingredients for them were not found, so treat them as **not for ours** until checked.",
         "The flags above come from the dish names (SteamAH) and from the few ingredient lists seen in pictures: the veal and ham roll shows a ham leg and a wine bottle (`057-assistant-works-during-service.jpg`), so a sauce elsewhere may hide wine too. By general cooking knowledge, not from a source on this game, tonkotsu is a pork-bone broth, gyoza, ramen and curry are often made with pork, and a cordon bleu is usually filled with ham. The game's own ingredients for the Japanese dishes and for the sea bass cordon bleu were not found: treat them as **not for ours** until checked."),
        ("27 of the 80 dish lines name pork or alcohol in at least one version. Replace:",
         "27 of the 80 dish lines carry pork or alcohol in at least one version. Replace:"),
        ("| Pork broth or pork filling (ramen, gyoza, curry) | Chicken or mushroom broth, chicken or vegetable filling |",
         "| If the ramen, gyoza or curry use pork (not found) | Chicken or mushroom broth, chicken or vegetable filling |"),
    ],
    '07-controls-and-interface.md': [
        ("About 14 negative reviews ask for saving by hand.",
         "About 14 negative reviews are about saving or dead ends (09, point 15), and a word search finds at least five that ask to save by hand."),
        ("X cancels a placed piece, Y goes to the next step", "X cancels the piece in hand, Y goes to the next step"),
    ],
    '09-what-players-disliked.md': [
        ("(10 h, 33 found it helpful)", "(10 h, 33 found it helpful, positive)"),
        ("(51 h, 35 helpful)", "(51 h, 35 helpful, positive)"),
        ("I came to realise how shallow this game is.\" (134 h)", "I came to realise how shallow this game is.\" (134 h, positive)"),
        ("I'm just a dishwasher.\" (translated from Chinese, 23 h)", "I'm just a dishwasher.\" (translated from Chinese, 23 h, positive)"),
        ("(43 h, 43 helpful)", "(43 h, 43 helpful, positive)"),
        ("(102 h, 36 helpful)", "(102 h, 36 helpful, positive)"),
        ("at the same time\" (45 h), while", "at the same time\" (45 h, positive), while"),
        ("(29 h, 25 helpful)", "(29 h, 25 helpful, positive)"),
        ("(3 h, 14 helpful)", "(3 h, 14 helpful, positive)"),
        ("(4 h, 90 helpful, from a Chinese review)", "(4 h, 90 helpful, positive, from a Chinese review)"),
        ("(translated from Chinese, 55 h, 129 helpful)", "(translated from Chinese, 55 h, 129 helpful, positive)"),
        ("(9 h, 37 helpful)", "(9 h, 37 helpful, positive)"),
        ("(translated from German, 2 h, 202 helpful)", "(translated from German, 2 h, 202 helpful, positive)"),
        ("out of order\" (18 h)", "out of order\" (18 h, positive)"),
        ("for service the next day\" (12 h)", "for service the next day\" (12 h, positive)"),
        ("There is no business management in this game.\" (134 h)", "There is no business management in this game.\" (134 h, positive)"),
        ("too much money, too little experience\" (translated from Chinese, 30 h)", "too much money, too little experience\" (translated from Chinese, 30 h, positive)"),
        ("(translated from Chinese, 49 h, shortened)", "(translated from Chinese, 49 h, positive, shortened)"),
        ("| 11 | Time pressure, feels like work | about 32 | (in 2 to 4) |", "| 11 | Time pressure, feels like work | about 32 | not counted separately |"),
        ("July 2023 reviews were 68 % positive (42 of 61), against 76 % in June and 82 % in August (Steam review history).",
         "July 2023 reviews were 69 % positive (42 of 61), against 77 % in June and 82 % in August (Steam review history)."),
        ("Poor months later (November 2024: 70 %, December 2025: 61 %) match no patch",
         "Poor months later (November 2024: 71 %, December 2025: 62 %) match no patch"),
    ],
}

errors = 0
for name, reps in EDITS.items():
    path = BASE / name
    text = path.read_text(encoding='utf-8')
    for old, new in reps:
        n = text.count(old)
        if n != 1:
            errors += 1
            print(f'{name}: found {n} times: {old[:70]}')
            continue
        text = text.replace(old, new)
    with path.open('w', encoding='utf-8', newline='') as fh:
        fh.write(text)
print('errors', errors)
