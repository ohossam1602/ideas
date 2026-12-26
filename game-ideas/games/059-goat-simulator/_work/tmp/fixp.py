def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
rep('00-overview.md', "9.99 USD, on sale for 1.99; three paid add-ons 3.29 each; bundle with everything 20.85, on sale 3.70; Remastered 14.99 (Steam US, 2026-12-25)", "9.99 USD, on sale for 1.99; three paid add-ons 4.99 each (sale 0.99); bundle of the game, soundtrack and add-ons 30.95 (sale 5.53); Remastered 29.99 (sale 9.89) (Steam US, 2026-12-25)")
f = '03-progression-and-economy.md'
rep(f, "| GoatZ | 3.29 | 0.65 | Launched at 4.99 on phones |", "| GoatZ | 4.99 | 0.99 | Also 4.99 at its phone launch |")
rep(f, "| PAYDAY | 3.29 | 0.65 | Made with the PAYDAY studio |", "| PAYDAY | 4.99 | 0.99 | Made with the PAYDAY studio |")
rep(f, "| Waste of Space | 3.29 | 0.65 | |", "| Waste of Space | 4.99 | 0.99 | |")
rep(f, "| Soundtrack | 4.39 | 0.87 | |", "| Soundtrack | 5.99 | 1.19 | |")
rep(f, "| \"The GOATY\" bundle | 20.85 | 3.70 | All of the above |", "| GOATY bundle | 30.95 | 5.53 | The game, the soundtrack and the three add-ons |")
rep(f, "| Remastered | 14.99 | 4.94 | All PC add-ons plus one phone map; 24.99 GBP on Xbox, Game Pass from day one (TheXboxHub) |", "| Remastered | 29.99 | 9.89 | All PC add-ons plus one phone map; 24.99 GBP on Xbox, Game Pass from day one (TheXboxHub) |\n| Upgrade bundle (game and Remastered) | 39.98 | 9.50 | |")
rep('06-sound-and-music.md', "released 26 Nov 2014, 4.39 USD (on sale 0.87)", "released 26 Nov 2014, 5.99 USD (on sale 1.19)")
