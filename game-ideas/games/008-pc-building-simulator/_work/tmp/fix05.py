import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\05-story-and-characters.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)


rep("Our own time, spring 2018, an English-speaking town without a name.",
    "Our own time (the career calendar begins on 1 January 2018), an English-speaking town without a name.")
rep("- **Marked.** In the inbox a wrench stands for a story job, a fan for a random one, a person for a plain message (see `030-joke-mail-how-do-i-send-an-email.jpg`).",
    "- **Icons.** In the inbox job mails carry a wrench or a fan, other letters a person. What tells wrench from fan was not found (looked in the pictures, saved guides and wiki pages): it is not story against random job, since the story customer Blake has a wrench in `028-invoice-with-customer-review.jpg` and a fan in `030-joke-mail-how-do-i-send-an-email.jpg`, and random customers carry both (`028`, `098-healer-mail-with-repair-rites.jpg`).")
rep("- **You cannot answer.** The player only takes or refuses work. No choice changes a story, as far as the sources tell.",
    "- **Hardly any answering.** In the main career the player only takes or refuses work. In the Esports chat he can also answer, but only with one of seven emoji buttons (`066-chat-with-a-player-emoji-answers.jpg`; sending 100 is a hidden achievement; an effect of the chosen emoji was not found). The choices that move the Esports story are which team's offer to take (section 5). No other choice that changes a story was found.")
rep("Manager Tucker Clarke: \"Hey champ! How's your head? The doc said you might have some gaps in your memory.\" He says you are the star player and the firm ends at midnight if you do not win, then: \"just kidding about that last one. You're tech support\" (`062-team-managers-weekly-mail.jpg`).",
    "Manager Tucker Clarke greets you as champ, asks after your head and warns that the doctor expects gaps in your memory. He says you are the star player and the firm ends at midnight if you do not win, then: \"just kidding about that last one. You're tech support\" (`062-team-managers-weekly-mail.jpg`).")
rep("| The printer | the real enemy: switch off and on, else hit it five times (\"PC LOAD LETTER\") |",
    "| The printer | the real enemy: switch off and on, else hit it (mending five printers this way is the achievement \"PC LOAD LETTER\") |")
rep("A full list of the IT stories was not found (looked in TV Tropes, Namuwiki, patch notes, reviews).",
    "Three more story lines are named only by their achievements (Steam guide 1794584293): playing cupid for two sweethearts on the HypeReach project, getting the band Mangled Cabbage together for a last concert, and launching a game called Yoga Simulator. A full list of the IT stories was not found (looked in TV Tropes, Namuwiki, patch notes, reviews, achievement guides).")
rep("A reaction to what you really did: customers do not see that you changed their desktop picture (TV Tropes).",
    "A reaction to what you really did: in the base career customers do not see that you changed their desktop picture (TV Tropes; the two add-ons answer this with hidden goals, where some clients ask for a certain picture and pay extra).")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()))
