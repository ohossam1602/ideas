def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
t=open('05-story-and-characters.md',encoding='utf-8').read()
i=t.index('1. **The first journey (Spirits'); j=t.index('5. **The plague.**')
t=t[:i]+'''1. **The book.** After earlier journeys Jake Higgins writes "The Spirits of Amazonia" (`057-jakes-book-spirits-of-amazonia.jpg`). A side remark about a hidden people's strange immunity makes him famous, then hated: a liar for some, for others the man who gave them away. Gold diggers, traffickers and drug makers follow his trail (P333; a reader's letter in the game blames him, TV Tropes).
2. **Mia falls ill** with cancer, of the lung by P333, who gives 200,000 dollars as the price of the first treatment. Jake can't pay. Now he takes the offer of Omolu that he had refused.
3. **The search (Spirits of Amazonia).** He comes by boat to find the people and their medicine, wins the trust of three villages, is received at last, and leaves with mushrooms from a cave. That this lies after the book is our conclusion: in Spirits he already knows what he is looking for (Kosgames). The sources only say "prequel".
4. **The miracle.** The green fungus heals cancer. Mia gets well; about six good months follow, "the best six" of her life, as one player remembers her words (Steam discussion). Newspapers celebrate (`061-room-with-newspapers.jpg`), Omolu sells the drug to the world; people queue for it in Brazil.
'''+t[j:]
open('05-story-and-characters.md','w',encoding='utf-8').write(t)
ed('05-story-and-characters.md',[
('"It\'s in the children" is the hint (N346)','"its in the children" is the hint (N346)'),
('"constantly whining", and "over the top" (N691, P734)','"constantly whining", and "over the top" (P691, P734)'),
('| Near nakedness, a kiss of death by burning | Clothing; a quiet burial |','| Near nakedness | Clothing, cloaks of leaves, painted shields |\n| Burning the dead on pyres for points | A quiet burial that nobody counts |'),
('**Jake Higgins.** White, middle-aged by voice (guess); the sources','**Jake Higgins.** A white man from outside (TV Tropes); the sources'),
('As a voice she is help and bait at once; sometimes she says things only he can know. A few','As a voice she is help and bait at once; their talk is layered with something that is "not quite right" (N639). A few'),
('posters on the poison frog and on the immune people','posters on the poison frog, the lost tribe and the vine'),
('finds the radio and hears, as later too, Mia at the base (the award "This is Jake Higgins...": report to the base).','finds the radio and reports to the base (award "This is Jake Higgins..."); later he talks with Mia over it.'),
('Hunters whose water is poisoned with drums of waste, by the cartel (the letter to Paco).','Hunters whose water is poisoned with heaps of waste, by the letter to Paco the work of the cartel.'),
])
