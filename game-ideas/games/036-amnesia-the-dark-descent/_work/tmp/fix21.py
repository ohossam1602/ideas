fn = '03-progression-and-economy.md'
s = open(fn, encoding='utf-8').read()
start = s.index("**Sales and discounts**")
end = s.index("The studio wrote that with a publisher")
table = """**Sales and discounts**

| Time | What happened | Source |
|---|---|---|
| spring 2010 | pre-orders at a discount; the developers' commentary was promised from 2,000 orders; the pre-order price was lowered by 50% when the Humble Indie Bundle ran (May) | Grip, The Escapist, 2011 |
| first month | 36,000 copies; 24,000 were needed to survive; 15,000 were pre-orders | Frictional, Oct 2010 |
| first year | 391,102 copies, about 75% of them in sales; about half of all income from discounts; 6,000 a month at full price | Frictional, Sept 2011 |
| 15 September 2015 | free for 24 hours and then kept for ever (80% off all older games, before SOMA) | Steam news |
| February 2018 | a player got it through Humble Bundle | review P465 |
| two years after release | about 1.36 million copies, 3.6 million USD income; making cost about 360,000 USD | Wikipedia |

"""
s = s[:start] + table + s[end:]
open(fn, 'w', encoding='utf-8', newline='\n').write(s)
print("ok")
