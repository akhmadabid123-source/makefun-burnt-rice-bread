"""Exactly three steps to rescue the top layer of scorched rice.

Step 1 protects texture and keeps char out (no stir/scrape, leave
the bottom centimetre), step 2 cuts the burnt smell (white bread
drinks the smoke for 10 covered minutes), step 3 fluffs with a fork
so grains stay separate. Only pot, spoon, bowl, bread, fork.
"""

import os

# Naming the layer left behind ("scorched") makes step 1 unambiguous:
# the pale top rice is saved, the burnt bottom never leaves the pot.
ENTRY = (
    "1) Off the heat, don't stir or scrape: spoon the pale top rice "
    "into a warm clean bowl, leaving the scorched bottom centimetre behind. "
    "2) Lay a slice of white bread on top, cover 10 minutes to drink "
    "the smoke, then discard it. 3) Fluff with a fork, never a spoon, "
    "and serve."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
