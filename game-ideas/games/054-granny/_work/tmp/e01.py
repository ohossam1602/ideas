p = r'D:/Omar Games/games/054-granny/01-gameplay.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('| Vases, cans and other loose things | when you touch or knock them over | Yes; the vase in the first bedroom is the classic first mistake and the classic first tool |',
    '| Vases, cans and other loose things | when you touch or knock them over; one painting even falls when you pass it (a player, January 2019) | Yes; the vase in the first bedroom is the classic first mistake and the classic first tool |')
rep('| Hit her with the car | not found | | | | One player only heard of it and never managed it (January 2019); unconfirmed |',
    '| Hit her with the car | not found | | | | A player names the car as one way to get rid of her for a while (June 2023, translated); another had only heard of it and never managed it (January 2019) |')
rep('BlueStacks writes that Extreme makes the front door "impossible".', 'A player who has finished the game on Extreme writes that on every other level she cannot catch a running player (March 2025, translated), against the table above where Hard is already slightly faster. BlueStacks writes that Extreme makes the front door "impossible".')
rep('**Senses.** Hearing is perfect.', '**Senses.** Hearing is perfect. One player writes that she sometimes knows the hiding place although she did not see him get in, most often on Extreme (October 2024).')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
