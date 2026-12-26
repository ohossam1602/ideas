import sys
def edit(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        if s.count(old)!=1: print('MISMATCH',p,s.count(old),old[:70]); continue
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8',newline='').write(s); print('done',p)
edit('00-overview.md',[
 ("| Add-ons | 9 on Steam, 0 to 6.59 USD each; all seven game items in one bundle 45.83 USD | (Steam, 2026-12-25) |",
  "| Add-ons | 9 on Steam, 0 to 11.99 USD each. The base game and six paid add-ons cost 82.93 USD one by one; the Complete Bundle takes 30% off that | (Steam, US prices, 2026-12-25) |"),
 ("| Price | 19.99 USD, on sale for 4.99 USD on 2026-12-25 | (Steam) |","| Price | 19.99 USD, on sale for 4.99 USD on 2026-12-25 (US prices; Steam shows other amounts in other countries) | (Steam) |"),
 ("| 2021-07-29, 10.49 USD |","| 2021-07-29, 19.99 USD |"),
 ("| 2026-03-31, 12.49 USD |","| 2026-03-31, 24.99 USD |"),
])
edit('02-content.md',[
 ("| Add-on | Date | Price on Steam (sale) |","| Add-on | Date | US price on Steam, USD (sale) |"),
 ("| Cooking with Food Network | 2019-10-24 | 3.99 (0.99) |","| Cooking with Food Network | 2019-10-24 | 6.99 (1.74) |"),
 ("| Cakes and Cookies | 2020-06-11 | 6.59 (1.97) |","| Cakes and Cookies | 2020-06-11 | 11.99 (3.59) |"),
 ("| Pizza | 2020-11-12 | 6.59 (1.97) |","| Pizza | 2020-11-12 | 11.99 (3.59) |"),
 ("| Shelter | 2021-11-18 | 6.59 (1.97) |","| Shelter | 2021-11-18 | 11.99 (3.59) |"),
 ("| Sushi | 2024-06-13 | 5.79 (1.73) |","| Sushi | 2024-06-13 | 9.99 (2.99) |"),
 ("| BBQ | 2025-10-16 | 5.79 (2.31) |","| BBQ | 2025-10-16 | 9.99 (3.99) |"),
 ("| Classic Porcelain, Collection Pack | 2026-12-17 | 2.49 (1.49) |","| Classic Porcelain, Collection Pack | 2026-12-17 | 2.99 (1.79) |"),
])
edit('03-progression-and-economy.md',[
 ("| Paid add-ons | Seven: 2.49 to 6.59 USD on Steam. On PlayStation and Xbox dearer: about 9.60 to 10 USD each on Xbox |",
  "| Paid add-ons | Seven: 2.99 to 11.99 USD on Steam (US prices, 2026-12-25); about 9.60 to 10 USD each on Xbox (Microsoft store) |"),
 ("| Bundle | All seven items 45.83 USD, 9.49 USD on sale |","| Bundle | Complete Bundle (base game and six add-ons): 82.93 USD one by one, 30% off as a bundle; 17.12 USD during the sale of 2026-12-25 |"),
])
edit('09-what-players-disliked.md',[
 ("Prices: base 19.99 USD (4.99 on sale), add-ons 3.99 to 6.59 (Steam, 2026-12-25).","Prices: base 19.99 USD (4.99 on sale), paid add-ons 2.99 to 11.99 USD (Steam, US prices, 2026-12-25)."),
])
edit('10-similar-games.md',[
 ("Release dates, developers, normal prices and shares of positive reviews come from the Steam store pages (read 2026-12-25; all languages).",
  "Release dates, developers and shares of positive reviews come from the Steam store pages (read 2026-12-25; all languages); prices are the normal United States prices from the Steam store interface (2026-12-25), without sales."),
 ("| 2026-03-31 | 12.49 | 50% of 891 |","| 2026-03-31 | 24.99 | 50% of 891 |"),
 ("| 2023-02-23 | 14.99 | 81% of 791 |","| 2023-02-23 | 29.99 | 81% of 791 |"),
 ("| 8.29 | 79% of 1,642 |","| 17.99 | 79% of 1,642 |"),
 ("| 2022-08-04 | 10.49 | 96% of 12,884 |","| 2022-08-04 | 19.99 | 96% of 12,884 |"),
 ("| 2018-08-07 | 12.49 | 93% of 14,812 |","| 2018-08-07 | 24.99 | 93% of 14,812 |"),
 ("| 2013-04-19 | 5.79 | 82% of 8,511 |","| 2013-04-19 | 9.99 | 82% of 8,511 |"),
 ("| 2016-04-05 | 10.49 | 91% of 3,097 |","| 2016-04-05 | 19.99 | 91% of 3,097 |"),
 ("| 2022-09-14 | 4.49 | 68% of 1,113 |","| 2022-09-14 | 19.99 | 68% of 1,113 |"),
 ("| 2024-12-10 | 7.99 | 84% of 4,596 |","| 2024-12-10 | 14.99 | 84% of 4,596 |"),
 ("| 2022-05-03 | 8.49 | 61% of 637 |","| 2022-05-03 | 15.99 | 61% of 637 |"),
])
