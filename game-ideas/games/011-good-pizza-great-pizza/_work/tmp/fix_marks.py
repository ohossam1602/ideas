import io, sys
sys.stdout.reconfigure(encoding='utf-8')
def rep(f, old, new, count=1):
    s = io.open(f, encoding='utf-8', newline='').read()
    c = s.count(old)
    if c < 1:
        print('MISS', f, old)
        return
    s = s.replace(old, new, count)
    io.open(f, 'w', encoding='utf-8', newline='').write(s)
    print('ok', f, c, old[:40])
rep('02-content.md', '(Steam guide; **not for ours**)', '(Steam guide; **not for ours**: clean version, a pie with beef and turkey)')
rep('02-content.md', "the couple's story *(not for ours)*", "the couple's story *(not for ours; clean: a story about old friends)*")
rep('02-content.md', 'guild, 9+ characters; dice *(not for ours)*', 'guild, 9+ characters; dice *(not for ours; clean: the result follows from how the player prepared)*')
rep('10-similar-games.md', 'we take only the clue method, for an ordinary riddle such as a lost family recipe', 'clean replacement: only the clue method, for an ordinary riddle such as a lost family recipe')
idx = 'images/index.md'
rep(idx, '(lucky charm, not for ours)', '(lucky charm, not for ours; clean: a potted plant)')
rep(idx, '(Beckoning cat on the counter: lucky charm, not for ours.)', '(Beckoning cat on the counter: lucky charm, not for ours; clean: a potted plant.)')
rep(idx, 'is astrology, not for ours.)', 'is astrology, not for ours; clean: a favourite dish.)')
rep(idx, '(Bottles that look like wine on the shelf: not for ours.)', '(Bottles that look like wine on the shelf: not for ours; clean: bottles of olive oil.)')
rep(idx, '(lucky charm: not for ours)', '(lucky charm: not for ours; clean: a pizza-slice mascot)')
rep(idx, '(The pizza "cult" with predictions: not for ours.)', '(The pizza "cult" with predictions: not for ours; clean: a cooking club that holds tastings.)')
rep(idx, '(Risen dead and prophecy: not for ours.)', '(Risen dead and prophecy: not for ours; clean: a museum guide in costume who recites poems about the past.)')
rep(idx, '(His token offer is speculation: not for ours.)', '(His token offer is speculation: not for ours; clean: a share in a delivery bicycle.)')
