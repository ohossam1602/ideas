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

a = '04-art-and-look.md'
rep(a, '- Since 2025 and 2026 some guests are drawn as whole figures sitting at tables (033, 057).',
       '- Since September 2026 some guests are drawn as whole figures sitting at tables (033, 057; P973).')
rep(a, '| Walls at the start | cream, lower part dusty rose | #F0E3DC / #DE9A94 | 004, 005 |',
       '| Walls and floor at the start | red brick, pink and cream chequers | #A5545C / #E9BDB6 | 004, 002 |\n| Bought wall paint (day 21) | cream, lower part dusty rose | #F0E3DC / #DE9A94 | 005 |')
rep(a, '- Guests slide up from below the counter and mumble; the news reader and the dog move in a few frames behind the scan lines of an old television (032, 098).',
       '- Guests mumble (players). That they slide up from below the counter and that the news reader and the dog move in only a few frames behind the scan lines of an old television (032, 098) is a guess.')
rep(a, '- The dough is thrown and rolled, sauce and cheese spread with the hand, pieces land with a slap. The conveyor carries the pizza through the oven, behind a dark window you see it wander (014).',
       '- The dough is tossed, the sauce swirled, pieces land with a slap (store texts). The conveyor carries the pizza through the oven (014); that you see it wander behind the dark window is a guess.')

rep('07-controls-and-interface.md', 'New players of chapter 1 see icons of events that they may not enter before day 8.',
    'New players see event icons at once (picture 050, day 3), while the story events of 2024 to August 2026 asked for a save past day 8 (announcements); in December 2026 a day-6 shop is already in the winter event (033).')
rep('01-gameplay.md', 'From chapter 1 (since 2025 past day 8) the game offers an event every few weeks,',
    'From chapter 1 the game offers an event every few weeks (the announcements of 2024 to August 2026 asked for a save past day 8, picture 033 shows a day-6 shop in the winter event of 2026),')
rep('06-sound-and-music.md', '- **Silence as a secret:** a famous composer walks in only when all sound is switched off and the jukebox is removed. "Classical" joke, no cost.',
    '- **Silence as a secret:** in 2023 Mozart walked in only when all sound was switched off and the jukebox was removed (Gamer Journalist, July 2023); P888 suggests that such hidden famous guests are gone today. A joke that cost almost nothing.')
rep('05-story-and-characters.md', 'a famous composer comes when you switch all sound off', 'a famous composer came when you switched all sound off (guides of 2023)')

rep('images/index.md', 'Seven regular customers behind the counter of the undecorated shop:', 'Seven regular customers behind the counter of the shop with brick walls and plain red tables:')
rep('images/index.md', 'behind the window the PizzaCon hall with a crowd at the barriers and a delivery rider on a scooter.',
    'behind the window the PizzaCon hall with a crowd at the barriers and a delivery rider on a scooter; on the counter a large jackal-headed figure of an old god (not for ours; clean: a figure of a pizza chef).')
