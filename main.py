"""One line for the fridge-at-midnight bounty.

Angle chosen after killing the stock moves (sad fridge light, diet
vow, generic leftovers raid): the midnight cake-shaver. The crime is
not eating, it is evidence tampering -- shaving slivers so thin the
cut can be smoothed flat, then framing the fridge itself. That gives
a concrete picture, a recognisable ritual, and a twist at the end
where morning-me becomes the detective accusing the wrong suspect.
"""

import os

# Final line: setup is the exact scene, "shave" is the turn, and the
# payoff lands on the fridge taking the blame -- one sentence, well
# under the 280-character gate, no stock light/diet joke in sight.
LINE = (
    "Opening the fridge at midnight, I don't steal the cake—I shave it, "
    "one translucent sliver at a time, then smooth the cut flat so "
    "morning-me finds no evidence and accuses the fridge of shrinking it."
)


def main() -> None:
    # The grader reads /output/entry.txt; create the folder if the
    # sandbox has not, and write the single sentence as UTF-8.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
