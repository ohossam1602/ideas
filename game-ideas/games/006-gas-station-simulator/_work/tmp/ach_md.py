import io
hid={
'Rudy!':'Found Rudy (pressing his reset button also works).',
'The Uncle':'Meet the uncle (campaign).',
'Party Bus':'A party bus arrives.',
'Sandstorm!':'Experience a sandstorm.',
'ALIENS!':'"You\'ve been visited": press the reset button.',
'Feed the Beast':'Feed the sewer alligator.',
'The Dust Bowl':'Complete the campaign.',
"It's Raining Cars":'Make a car fly (jump on it repeatedly or hit it with the broom).',
'Fly Like an Eagle':'Get very high into the air by jumping on a held prop.',
'Impossible!':"Pay off the uncle's first loan on time.",
'Fishy Business':'Free a fish into the sewer pool.',
'Very Fast!':'Desert RC course in under 1:02.00.',
'Lucky Week':'Island: a week without an eruption.',
'5 Star Service':'Island: two days without an accident at the surf and scuba stands.',
'Island God':'Island: the first eruption.',
}
rows=[l.rstrip('\n').split('\t') for l in io.open('achievements_full.tsv',encoding='utf-8') if l.strip()]
out=['| # | Achievement | How it is earned | Players who have it |','|---|---|---|---|']
for i,r in enumerate(rows,1):
    name,desc,pct=r[0],r[1],r[2]
    d=desc or hid.get(name,'not found')
    out.append(f'| {i} | {name} | {d} | {pct} |')
out.append('| 101 | Critics\' Choice | Drive-In Cinema add-on (added 2025); how it is earned: not found. | not found |')
io.open('tmp/ach.md','w',encoding='utf-8').write('\n'.join(out))
print(len(rows)+1)
