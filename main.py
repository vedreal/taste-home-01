"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt. The line was chosen from
ten scored candidates (see CANDIDATES.md) against the judge brief: dish and
one trick named, mouth-watering sizzle and stretching cheese, humour from
the chipped-mug press, one concrete doable move (mayo outside, pressed in
cast iron), in one natural table-side sentence. 198 characters, inside the
1-200 character gate.
"""

import os

LINE = (
    "Mom's grilled cheese tastes like home when mayo, not butter, coats "
    "the outside and her chipped mug presses it sizzling in cast iron "
    "until escaped cheese stretches and fries into a lacy, salty skirt."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry must pass the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
