import io
def sub(p,a,b,n=1):
    s=io.open(p,encoding='utf-8').read()
    c=s.count(a)
    if c<1: print('MISSING',p,a[:60]); return
    s=s.replace(a,b,n)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
    print('ok',p[:2],a[:40])
PR='pre-release build of July 2021'
g='01-gameplay.md'; c='02-content.md'; pe='03-progression-and-economy.md'; st='05-story-and-characters.md'; ui='07-controls-and-interface.md'
sub(ui,'| Windowed mode | Alt+Enter | n/a |\n','')
sub(ui,'yes; AZERTY problems reported (2022, 2024)','yes; AZERTY fixes in patches of February 2023 and April 2024; a July 2026 review still has to set the keys to ZQSD again at every start (N906)')
sub(ui,'Current builds show twelve:','Steam store screenshots read in December 2026 show twelve:')
sub(ui,'Fire (pictures 036, 037).','Fire (pictures 036, 037, '+PR+'; staff were reworked in the Employee Update of September 2023).')
sub(ui,'(pictures 031, 032): fly-over view','(pictures 031 and 032, the second from the '+PR+'): fly-over view')
sub(c,'costs $500 | Tidal Wave','costs $500 (guide 3290233359) | Tidal Wave')
sub(c,'Example buying prices on a current-build order screen: Cerveza $33 for 20, Fuchon $78.50 for 25, Whiskey Original $88 for 20 (picture 028).','Example buying prices per lot in the cart on a Steam store screenshot read in December 2026: Naranja $36, Mr. Burton $25.50, Bold Almond $11.50, Purple Doughnut $10.50, plus a $25 delivery fee (picture 028).')
sub(c,'| Named in the uncle\'s first letters about inventory |','| Named in the uncle\'s first letters about inventory (mail list in picture 026, '+PR+') |')
sub(g,'(the uncle\'s first letter, picture 026; players','(the uncle\'s first letter, picture 026, '+PR+'; players')
sub(g,'painting, sweeping, lockpicking (picture 026).','painting, sweeping, lockpicking (picture 026, '+PR+').')
sub(g,'a tanker comes and you turn the valve (picture 017).','a tanker comes and you turn the valve (picture 017, '+PR+').')
sub(g,'(red in 2021 guides, yellow in the current build)','(red in a 2021 guide, yellow in picture 013, a Steam store screenshot read in December 2026)')
sub(pe,'(uncle\'s first letter, picture 026)','(uncle\'s first letter, picture 026, '+PR+')')
sub(pe,'(spelling as on screen, picture 025)','(spelling as on screen, picture 025, '+PR+')')
sub(pe,'Shown on a 2021 pre-release door (picture 047)','Shown on a door sign (picture 047, '+PR+')')
sub(pe,'on a current-build order screen with a 200-litre tank (picture 027)','on a Steam store screenshot read in December 2026, tank of 200 litres (picture 027)')
sub(st,'since "family keeps an eye on each others\' backs" (picture 026).','since "family keeps an eye on each others\' backs" (picture 026, '+PR+').')
