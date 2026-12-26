import sys, io
sys.stdout.reconfigure(encoding='utf-8')
base = r"D:\Omar Games\games\011-good-pizza-great-pizza"
def rep(fn, pairs):
    p = base + "\\" + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("MISS", fn, n, old[:70])
            continue
        s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print("done", fn)

rep("08-what-players-liked.md", [
 ('(P675, 67 helpful, Spanish)', '(P675, 67 helpful, translated from Spanish)'),
 ('(P153, 103 helpful, Turkish)', '(P153, 103 helpful, translated from Turkish)'),
 ('(P915, 37 helpful, Russian)', '(P915, 37 helpful, translated from Russian)'),
 ('(N727, in a negative review)', '(N727, a negative review, translated)'),
 ('(P847, Japanese)', '(P847, translated from Japanese)'),
 ('(P888, 651 hours, Chinese)', '(P888, 651 hours, translated from Chinese)'),
 ('"every update is a happy return" (P888)', '"every update is a happy return" (P888, translated)'),
 ('(P775, 38 helpful, Russian)', '(P775, 38 helpful, translated from Russian)'),
 ('(P528, 41 helpful, Korean)', '(P528, 41 helpful, translated from Korean)'),
 ('"Every time I play I want a pizza loaded with toppings" (N727, Japanese)', '"Every time I play I want a pizza loaded with toppings" (N727, translated from Japanese)'),
])

rep("09-what-players-disliked.md", [
 ('(N758, 46 helpful, Brazilian)', '(N758, 46 helpful, translated from Portuguese)'),
 ('(N14, 125 helpful, Korean)', '(N14, 125 helpful, translated from Korean)'),
 ('"Don\'t play more than two hours in a row, you may lose your right arm" (P153, Turkish)', '"Don\'t play more than two hours in a row, you may lose your right arm" (P153, translated from Turkish)'),
 ('(N177, 148 helpful, Russian, shortened)', '(N177, 148 helpful, translated from Russian, shortened)'),
 ('mostly in the sense "this is not relaxing" and together with points 4 and 6.', 'mostly to say that the game does not relax them, and together with points 4 and 6.'),
 ('(N760, Chinese, 38 hours in all)', '(N760, translated from Chinese, 38 hours in all)'),
 ('(N810, December 2026, Brazilian, shortened)', '(N810, December 2026, translated from Portuguese, shortened)'),
 ('(N527, 24 helpful, Brazilian)', '(N527, 24 helpful, translated from Portuguese)'),
 ('(P144, 41 helpful, Chinese)', '(P144, 41 helpful, translated from Chinese)'),
 ('cut the list to 40 between 6 and 9 January', 'cut the list to 40 on 6 January'),
 ('- **Reason:** the thing people want most (relief) is the most expensive; the story asks for toppings at the same time, and these bring more work.', '- **Reason:** the thing people want most (relief) is the most expensive; the story asks for toppings at the same time, and these bring more work. More work hardly pays: by a player\'s price table a plain cheese pizza leaves 3.80 and a supreme with 108 topping clicks 4.70 (file 03, section 2).'),
 ('- **Reason:** the punishment is full and the reason stays vague. Asking costs mood.', '- **Reason:** the punishment is full and the reason stays vague. Asking costs mood. One order cannot be solved by asking at all: red and green fruits only, which also wants pesto and never says so, not even after "What?" (TV Tropes).'),
 ('| 4 to 13 hours | chapter 2: ten toppings, no helper, 30 dollars a day | 24.5% finish chapter 1, only 9.8% chapter 2 (Steam) |', '| 4 to 13 hours | chapter 2: ten toppings, no helper, 30 dollars a day | 24.5% of owners have the chapter 1 achievement, 9.8% that of chapter 2 (Steam, counted since January 2025) |'),
 ('| 40 to 100 hours | everything automated, days alike, chapter 5 stuck | P523 "after day 200 it becomes boring", N610 |', '| 40 to 100 hours | everything automated, days alike, chapter 5 stuck | P523 (a positive review): after day 200 it gets "boring and monotonous" (translated); N610: updates took away what had been won |'),
])
