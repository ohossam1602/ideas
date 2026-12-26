import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:/Omar Games/games/055-neighbours-from-hell/_work/tmp/mk12.py"
t = open(p, encoding="utf-8", newline="").read()
old = r'''  (r"store\.steampowered\.com/(api/appdetails|appreviews)\?appids=(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)|store\.steampowered\.com/appreviews/(521890|837470|356570|475550|704850|241240|658850|1659040)", "Price, release date, review totals"),
  (r"store\.steampowered\.com/app/(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)", "Store description, review rating"),'''
new = r'''  (r"store\.steampowered\.com/appreviews/", "Answered with Steam's front page; nothing used"),
  (r"store\.steampowered\.com/api/appdetails\?appids=(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)", "Price, release date, developer"),
  (r"store\.steampowered\.com/app/(521890|837470|356570|475550|704850|241240|658850|1659040|6200|3289090)", "Store description, price, review rating and totals"),'''
assert t.count(old) == 1
t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t)
print("ok")
