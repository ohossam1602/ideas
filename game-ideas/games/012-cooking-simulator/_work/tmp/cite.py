def edit(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        if s.count(a)!=1: print('MISMATCH',p,s.count(a),a[:60]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',p)
edit('01-gameplay.md',[
 ('and you may go on (review, 2020)','and you may go on (P120, Polish, 2020)'),
 ('Some recipe amounts could not be reached (review 2019)','Some recipe amounts could not be reached (N41, Chinese, 2019)'),
 ('a hot item held in cold water does not cool (review 2020)','a hot item held under water does not cool (N168, Chinese, 2020)'),
])
edit('03-progression-and-economy.md',[
 ('day 12 (Japanese review, 2019), day 15 (2019), four stars on day 18 (2019), still two stars on day 20 (Chinese review, 2022)',
  'day 12 (P72, Japanese, 2019), day 15 (N41, 2019), four stars on day 18 (N33, 2019), still two stars on day 20 (N407, Chinese, 2022)'),
 ('five stars after about 10 h (2021); highest level after about ten game days or 5 h (2026)',
  'five stars after about 10 h (P218, Japanese, 2021); highest level after about ten game days or 5 h (N991, 2026)'),
 ('(German review, 2023)','(N551, German, 2023)'),
 ('It is not fun" (review 2024)','It is not fun" (N817, 2025)'),
])
edit('05-story-and-characters.md',[
 ('"There is no actual plot to the game" (review 2019)','"There is no actual plot to the game" (P43, 2019)'),
 ('for a deeper narrative" (review 2023)','for a deeper narrative" (P566, 2023)'),
 ('one never sees one\'s own place (German review, 2023)','one never sees one\'s own place (N495, German, 2023)'),
 ('because of a fault (reviews 2024 and 2026)','because of a fault (N669, 2024; N971 and N973, 2026; the studio wrote on 2026-10-01 that it could not reproduce the missing rats)'),
])
edit('06-sound-and-music.md',[
 ('what is happening in the pans" (review 2019)','what is happening in the pans" (P43, 2019)'),
 ('When it was missing through a fault (Chinese review, 2026) the player gave up','One player reports no sound at all when frying and boiling, and no cure (N969, Chinese, 2026)'),
 ('gave an endless "SHHHHHHH" (review 2026)','gave an endless "SHHHHHHH" (N894, 2026)'),
 ('(2019, no main volume then)','(N1, 2019, no main volume then)'),
 ('"The music is unbearably loud and I can\'t change it"','"The music is unbearably loud and I can\'t change it" (N820, 2025)'),
])
