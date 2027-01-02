import sys
E=[
("01-gameplay.md","and two players found no way at all (Jun 2021, May 2022).","one player calls it nearly impossible from inside (Jun 2021), another says windows cannot be closed at all (May 2022)."),
("09-what-players-disliked.md","(five reviews, Nov 2020 to Feb 2026; two more found no way at all, Jun 2021 and May 2022)","(four reviews, Nov 2020 to Feb 2026; a fifth calls it nearly impossible, Jun 2021, a sixth says windows cannot be closed at all, May 2022)"),
("02-content.md","| Model and alarm not found (reviews, Oct 2019 and Aug 2026) |","| Model and alarm not found (review, Aug 2026; a player of Oct 2019 also took a car on the last mission) |"),
("12-sources.md","one found the phone spin-off.\n","""one found the phone spin-off.

## Word lists used for a count

| Count | Where | Words searched (upper and lower case alike), all hits read |
|---|---|---|
| 09, point 8: at least 15 of 997 negative reviews say that there is no manual or free save (counted again on 2027-01-02; 33 reviews hit, 18 of them speak of lost saves or something else) | 997 negative reviews | "no / without / lack / missing / add / need / cannot" shortly before "save", "manual" before "save", "quick save", "save anywhere"; the same sense in Chinese (手动, 主动, 中途, 自己, 不能 before 存档 or 保存), Japanese, Russian, German, Turkish, Spanish, French, Korean and Polish |
"""),
]
for f,o,n in E:
    s=open(f,encoding='utf-8').read(); assert s.count(o)==1,(f,o,s.count(o))
    open(f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
