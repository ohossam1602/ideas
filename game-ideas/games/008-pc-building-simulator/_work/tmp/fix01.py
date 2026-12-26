import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\01-gameplay.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)


rep("| Budget | the budget number | over it = 1 star; in practice about 10 % more is let through; story customers do not mind at all unless a goal states a sum |",
    "| Budget | the budget number | over it = 1 star, but ordinary jobs forgive about 10 % (two guides: Steam guide 2114760715, Namuwiki; one player wrote in February 2019 that 10 $ over cost him, N102); story customers do not mind at all unless a goal states a sum |")

rep("- **They do not notice:** the cheapest cooler or drive, missing slot covers, changed desktop pictures, a much better part than ordered, messy cables. Leaving a part out that is not asked for is no fault either (Namuwiki, TV Tropes).",
    "- **They do not notice:** the cheapest cooler or drive, missing slot covers, a much better part than ordered, messy cables, and in the base career a changed desktop picture (TV Tropes; in the two add-ons some clients ask for a certain picture as a hidden goal, sections 13 and 14). Leaving a part out that is not asked for is no fault either (Namuwiki, TV Tropes).")

rep("| Help | timers and hidden goals can be switched off or shown since 1.9 | Steam news 2020-10-29 |",
    "| Hidden goals | some clients have extra goals that the task list does not show, such as a certain desktop picture; meeting them pays extra money and experience | TV Tropes |\n"
    "| Answering | in the phone chat the player answers only with one of seven emoji buttons (a hundred sign, a pair of eyes, a grinning face, a cat, a monkey hiding its eyes, a smiling face, a face with sunglasses); sending 100 is a hidden achievement; whether the chosen emoji changes anything was not found (Steam guides, TV Tropes, patch notes, reviews) | 066; Steam guide 1794584293 |\n"
    "| Help | since 1.9 the timers can be changed and the hidden goals shown (difficulty settings) | Steam news 2020-10-29 |")

rep("| Printer | switch it off and on; if that fails, hit it (five hits give an achievement); the hitting can be switched off | TV Tropes; Steam news |",
    "| Printer | switch it off and on; if that fails, hit it (mending 5 printers by hitting them is an achievement); the hitting can be switched off | TV Tropes; Steam news; Steam guide 1794584293 |\n"
    "| Hidden goals and help | as in Esports, some clients have unlisted goals (a certain desktop picture, for example) for extra money and experience; difficulty settings in the pause menu | TV Tropes; Steam news 2021-10-28 |")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()))
