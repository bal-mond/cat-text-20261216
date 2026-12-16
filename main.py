"""The Funniest One-Line Text From Your Cat at 3 A.M.

Gate: one line, at most 120 characters, to /output/entry.txt.
Judge order: on-subject cat text first, then funny, human,
original, and specific over generic meme.

Candidates drafted and judged against that order:
1. "good morning. it's 3am. i've seen the bottom of the bowl and
   honestly? we need to talk about our priorities."
   - Human and dry, but the empty-bowl complaint is the stock
     cat text every entrant will send.
2. "hi. the bowl is empty in a way that feels personal. also i
   sat on your face at 2:58 and you did nothing. concerning."
   - Specific timestamp helps; two jokes split the punch.
3. "wake up. i hid your keys under the fridge so tomorrow has a
   quest. bring snacks for the quest giver."
   - A deed only this cat did, a consequence for tomorrow, and
     the cat calmly billing for it. One joke, three beats, and
     the last beat is the cat's whole personality.
4. "the red dot is back. i have it cornered in the kitchen.
   send backup and the good treats. this is not a drill."
   - Vivid, but laser-pointer is as stock as the empty bowl.

Pick: candidate 3. Revision on a second read: "hid" over
"knocked" (the cat is claiming intent, which is funnier), and
"quest giver" stays unhyphenated, the way a cat would text it.
"""

import os

# Final line, 100 of 120 characters: the deed, the consequence,
# and the invoice, in the order a cat would send them.
LINE = (
    "wake up. i hid your keys under the fridge so tomorrow has a "
    "quest. bring snacks for the quest giver."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
