# -*- coding: utf-8 -*-
"""Every like and dislike gets all five parts: what, how often, reason, quote, meaning."""
import sys, re, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

def block_edit(text, number, pairs, name):
    m = re.search(r"(?ms)^### " + str(number) + r"\. .*?(?=^### |^## |\Z)", text)
    if not m:
        sys.exit(f"{name}: block {number} not found")
    b = m.group(0)
    for old, new in pairs:
        if b.count(old) != 1:
            sys.exit(f"{name} block {number}: found {b.count(old)}x: {old[:80]!r}")
        b = b.replace(old, new)
    return text[:m.start()] + b + text[m.end():]

def load(n):
    return (ROOT / n).read_text("utf-8").replace("\r\n", "\n")

def save(n, t):
    (ROOT / n).write_text(t, "utf-8", newline="")

n = "08-what-players-liked.md"
t = load(n)
t = block_edit(t, 13, [("- **Quotes:**", "- **Why:** it ends before those who like it tire of it: no side tasks, no padding (their view; others tire sooner, see `09`).\n- **Quotes:**")], n)
t = block_edit(t, 15, [('- **What:** about 250 of the 993 reviews (25 %) are jokes: "warm family game", "gym for running", "dating game".',
                        '- **What:** joke reviews: "warm family game", "gym for running", "dating game".\n- **How often:** about 250 of the 993 reviews, 25 %.')], n)
save(n, t)

n = "09-what-players-disliked.md"
t = load(n)
t = block_edit(t, 6, [("- **For a new game:**", '- **Quotes:** "It does everything Amnesia: The Dark Descent did, only Amnesia did it better." (N58) - "If you want to play a scary horror game with good gameplay, rich levels and an unpredictable enemy (really), go play Alien Isolation." (N446)\n- **For a new game:**')], n)
t = block_edit(t, 14, [("- **Quotes:**", "- **Reason:** the battery pays for the one sense the game allows, so a shortage hurts at once and a surplus makes the rule meaningless.\n- **Quotes:**")], n)
t = block_edit(t, 16, [("- **Quotes:**", "- **Reason:** newer horror games gave the hunters more senses and the player more to do, so the old script shows.\n- **Quotes:**"),
                       ("unlike in newer games (in sum).", "unlike in newer games (in sum).\n- **For a new game:** measure against the newest hunters, not against 2013: at least one answer beyond run and hide.")], n)
t = block_edit(t, 17, [("- **Quotes:**", "- **Reason:** strong sway, a narrow green picture and quick changes between dark and light tire the eyes and the balance.\n- **Quotes:**")], n)
t = block_edit(t, 18, [("- **For a new game:**", '- **Reason:** much of the story stands in papers and notes; without one\'s own language it is lost.\n- **Quotes:** "Gameplay aside: no Chinese, no good review" (translated from Chinese, N889).\n- **For a new game:**')], n)
t = block_edit(t, 19, [("- **How often:**", "- **Reason:** the rules of the hardest mode and of the collection make one slip, freeze or missed paper cost a whole run.\n- **How often:**")], n)
m = re.search(r"(?ms)^### 19\. .*?(?=^## )", t)
b = m.group(0).rstrip("\n") + "\n- **For a new game:** make the one-life mode safe against crashes and menu slips, and count collections over several plays.\n\n"
t = t[:m.start()] + b + t[m.end():]
save(n, t)
print("08 and 09 completed")
