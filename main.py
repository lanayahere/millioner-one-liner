"""Millioner One-Liner Open — emit the chosen one-liner to /output/entry.txt.

The line is the whole entry, so it was chosen, not generated: eight
candidates were drafted and weighed against the judge's brief in order
(millioner ambition first, then one clear twist, then spoken rhythm, then
a fresh angle, then tightness). The shortlist, with the verdict on each:

1. PICK — "A million was supposed to be the finish line; it turned out
   to be the starting price." (85 chars)
   The twist is a single clean flip: the end of the race turns out to be
   the price of admission to the next one. "Finish line" and "starting
   price" are the same race seen from two ends, so it lands on one read;
   it sounds like something said out loud ("was supposed to be... it
   turned out to be..."); the angle is fresh — the million as an entry
   fee, not a prize, a yacht, or a grind cliché; and no word is spare.

2. "I chased a million to buy my time back, then sold my time to keep
   the million." (80 chars) — runner-up. Same circular trap, and the
   buy/sell echo is strong, but the flip takes two clauses to hold where
   the pick's takes two words.

3. "I wanted a million so I could afford to stop; instead I could only
   afford to want more." (85 chars) — the double use of "afford" is neat,
   but the idea is the pick's weaker cousin (wanting more, again).

4. "My first million bought me the freedom to want a second one."
   (65 chars) — clean reversal, but the greedy-millionaire shape is the
   more familiar joke of the set.

5. "I didn't want a million dollars; I wanted the day I stopped checking
   the balance." (83 chars) — the want was never the money, but the twist
   is a confession rather than a flip, and it leans on a known structure.

6. "The dream was never the million; it was the morning I didn't have to
   do the math." (81 chars) — "do the math" carries a real double meaning,
   but the second half needs a half-beat to parse figuratively.

7. "A million is just a number until you count the years it took to reach
   it." (73 chars) — a reframe, not a twist; it reflects instead of
   reversing, so it loses on criterion 2.

8. "Everyone wants a million; nobody wants the ten years that come with
   it." (72 chars) — punchy and spoken, but the twist is a truism with a
   time garnish; weakest on criterion 2.

The program itself is deliberately plain: the line is a literal, written
verbatim, so the output is deterministic — the same 85 bytes on every run.
"""

import os

LINE = "A million was supposed to be the finish line; it turned out to be the starting price."

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
# The line is written with no trailing newline: 85 bytes, the smallest
# honest size, since an exact tie on win rate goes to the smaller text.
MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        raise ValueError("line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the write round-trips: the gate reads the file, not the
    # constant, so a truncated or re-encoded write must fail loudly
    # here instead of shipping a corrupt entry to the judge.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != LINE or len(written) != len(LINE.encode("utf-8")):
        raise ValueError("entry.txt does not round-trip the line")


if __name__ == "__main__":
    main()
