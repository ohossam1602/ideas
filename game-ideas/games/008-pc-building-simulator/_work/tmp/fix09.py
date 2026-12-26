import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\09-what-players-disliked.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)


def after(line, addition):
    rep(line + '\n', line + '\n' + addition + '\n')


# gap 10
rep("- **What exactly:** the career begins with parts of 2015 to 2018 and reaches cards of 2019 at its end; Free Build stops at 2021. Missing at all: integrated graphics, optical drives, laptops, small and flat PCs, sound cards, anything after 2021 (full list in 02-content.md).",
    "- **What exactly:** the career begins with parts of 2015 to 2018, and the newest graphics cards (RTX 30 and RX 6000, of 2020 and 2021) open only at levels 31 to 34; Free Build has them at once, and nothing newer came. Missing at all: integrated graphics and optical drives (01, section 5), laptops, and sound cards (asked for in N192 and P47). Small computers are there (13 Mini-ITX boards, 52 micro and 13 cube cases in the last data), though the first small board opens only at level 16.")

# reasons
after("- **How often:** about 133.",
      "- **Reason:** many buyers build PCs themselves and hold the word \"simulator\" against their own bench: \"This game will NOT teach you how to build PCs/be realistic at all\" (N342). The gentleness is partly meant: the producer said that makers of parts would not have licensed a game where their hardware is thrown or melted (PC Games Insider, 2018-05-04).")
after("- **How often:** about 77, and 14 among the positive.",
      "- **Reason:** mail, shop and list are built for one job at a time, but a career soon runs several: \"either you switch between windows and menus very often, or you take a real notebook and keep all the accounts on paper\" (N336, translated from Russian).")
after("- **How often:** about 44.",
      "- **Reason:** the click that is held for the hundredth screw is the same as for the first, and the tools that would spare it come late and cost much (N371); players feel that the game does not respect their time (N783).")
after("- **How often:** about 42 on pay and debt, 33 want the crook play back.",
      "- **Reason:** cleverness stopped paying: whatever the parts cost, only the labour fee is earned, and \"at once the fun of cutting costs to the very limit was gone\" (N836, translated from Chinese).")
after("- **How often:** about 41 name it as main point, 20 of the positive ones too. A Russian text calls the game \"a simulator of starting 3DMark\" (N43, 375 votes, translated).",
      "- **Reason:** many jobs ask for a score, so the film runs after every change and holds that PC meanwhile; the same writer asks why one is made to run it \"again and again, sometimes for no reason at all\" (N43, translated).")
after("- **How often:** about 34.",
      "- **Reason:** big updates changed the career and broke old saves (N68), and with one autosave and few cloud slots, \"once the local save is overwritten there is no getting it back\" (N934, translated from Chinese).")
after("- **How often:** about 28.",
      "- **Reason:** there is no speech, but every job arrives as a mail that must be read: \"if you cant understand english well, (my friends case) You cant understand anything\" (N326).")
after("- **How often:** about 27.",
      "- **Reason:** the lesson is a separate item in the main menu, and the career goes on as if it had been taken (\"you're going to know all the components\", N497).")
after("- **How often:** about 14 say it straight; many of point 1 mean it.",
      "- **Reason:** money buys tools and shares and then nothing more; neither the place nor the story grows any further (N56, N371, quoted below).")

# point 9 (gap 11)
rep("10 $ over the budget = one star. One dust grain",
    "Going over the budget can cost a star too: one player lost one for 10 $ (N102, February 2019), although two guides say ordinary jobs let about 10 % pass (Steam guide 2114760715, Namuwiki). One dust grain")

# point 17
rep("- **It feels like work after work** (about 12 of the positive texts: P133, 228 votes: \"is this overtime?\", translated).\n",
    "- **It feels like work after work** (about 12 of the positive texts: P133, 228 votes: \"is this overtime?\", translated).\n- **Reason:** there are few switches: walking keys cannot go on mouse buttons (07, section 9), the start sound has no volume of its own, and there is no setting against jagged edges (PCGamingWiki); small for most players, a wall for a few.\n")

# bug table
rep("| Customer wants a part that opens only at a later level | 2019 to today | N108, N169, N717 |",
    "| Customer wants a part that opens only at a later level | 2019 to today | N108, N280, N717, P169 |")

# gap 1: wishes
rep("| Wish | Texts with the word (negative / positive) |\n|---|---|\n| Virtual reality | 7 / 36 (part of these are jokes) |\n| Laptops | 13 / 17 |\n| Integrated graphics | 14 / 16 |\n| Playing together | 3 / 17 |\n| Helpers and staff | 4 / 9 |\n| Rescue of data | about 10 / 3 |\n| Mods | 4 / 4; the makers refused mod support (Namuwiki) |\n| Shop front with customers coming in | N371, P174, P199 |\n| Decorating the first workshop | several; came with IT Expansion only for its rooms |\n\n(Search by words in our texts, not exact.)",
    "| Wish | Texts that ask for it (negative / positive) |\n|---|---|\n| Virtual reality | 1 / 9 (N378; P15, P33, P39, P68, P174, P215, P243, P463, P784) |\n| Laptops to repair or build | 4 / 8 |\n| Integrated graphics | 13 / 15 |\n| Playing together | 2 / 8 |\n| Helpers and staff | 2 / 6 |\n| Rescue or moving of the customer's data | 3 / 1 (N7, N162, N571; P37) |\n| Mods | 4 / 7; the makers refused mod support (Namuwiki) |\n| A shop front or bigger shop, with customers or staff | N371, P174, P199 |\n| Decorating the first workshop | 3 / 6; came with IT Expansion only for its rooms |\n\n(Counted by reading: words searched in several languages, then the hits read; jokes, ticked forms that only note a lack, and other meanings of a word are left out. A wish put in other words may be missing.)")

# gap 2: updates
rep("| 26 April 2018 | taking PCs apart and quitting the job | June 2018: 86 % positive after 90 to 94 |\n",
    "| 26 April 2018 | taking PCs apart and quitting the job | no fall in the month figures (April 90 %, May 91 %) |\n| 31 May 2018 | putting worse parts into a customer's PC (the crook play) | June 2018: 86 % after 91 |\n")
rep("| 28 November 2018 | old careers, free use of the budget | December 2018: 80 %, the lowest month of all |",
    "| 28 November 2018 | old careers, free use of the budget | December 2018: 80 % (November 96 %), the lowest month of all |")
rep("| 28 August 2019 | large budgets | September 2019: 84 % after 96 in the summer |",
    "| 28 August 2019 | large budgets | September 2019: 84 %, after 90 in August and 96 in July |")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()))
