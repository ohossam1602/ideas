import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
a = '08-what-players-liked.md'
b = '09-what-players-disliked.md'
rep(a, '"Keyword count" means a machine search. P numbers', '"Keyword count" means a machine search for words; it depends on the word list, so read such numbers as rough. P numbers')
rep(b, '"Keyword count" means a machine search for words.', '"Keyword count" means a machine search for words; it depends on the word list, so read such numbers as rough.')
rep(a, "- **How often:** 84 positive reviews mention physics (keyword count).", "- **How often:** about 80 positive reviews mention physics (keyword count).")
rep(a, "- **How often:** named in 13 positive and 16 negative reviews (keyword count).", "- **How often:** named in about 13 positive and 16 negative reviews (keyword count).")
rep(b, "Outlast is named in 55 negative and 41 positive reviews (keyword count);", "Outlast is named in about 55 negative and 45 positive reviews (keyword count);")
rep(b, "a keyword count finds remarks that death has no cost in 32 negative and 11 positive reviews.", "a keyword count finds remarks that death has no cost in about 30 negative and 10 positive reviews.")
rep(b, "- Keyword count: quit, uninstall or \"stopped playing\" in 70 negative and 74 positive reviews.", "- Keyword count: quit, uninstall or \"stopped playing\" in about 65 negative and 70 positive reviews.")
rep('06-sound-and-music.md', "- About 13 negative and 32 positive reviews mention the voice acting by name (keyword count).",
    "- The voice acting is named in about 15 negative and 32 positive reviews in English and in about 30 Russian ones, several of which praise the Russian dub (keyword count; P172, P251).")
