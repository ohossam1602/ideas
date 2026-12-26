import io, sys
sys.stdout.reconfigure(encoding='utf-8')
def rep(f, old, new, count=1):
    s = io.open(f, encoding='utf-8', newline='').read()
    c = s.count(old)
    if c < 1:
        print('MISS', f, old[:80])
        return
    s = s.replace(old, new, count)
    io.open(f, 'w', encoding='utf-8', newline='').write(s)
    print('ok', f, c, old[:40])
rep('02-content.md', '13 events with goals of their own and 6 decoration sales. Something with an end date ran on 255 of the 365 days; an event with goals on 204.',
    '13 events with goals of their own, 5 decoration sales and 3 early sales of kitchen sets (Halloween, autumn, winter). Something with an end date ran on at least 269 of the 365 days, an event with goals on 204 (counted to the announced end of the winter event, 30 December).')
rep('02-content.md', 'a new story (autumn: 14 parts) or a ladder of 14 levels with a "Hype Meter" (Halloween)',
    'a new story (autumn: 14 parts; Halloween: a story and 14 levels with a "Hype Meter")')
rep('09-what-players-disliked.md', 'In 2026 something with an end date ran on 255 of 365 days (own count from the announcements).',
    'In 2026 something with an end date ran on at least 269 of 365 days (own count from the announcements, to the announced end of the winter event).')
