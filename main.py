#!/usr/bin/env python3
"""The worst pickup line an AI could say.

One line, flat, over-helpful, faintly ominous: an AI that ran 10,000
simulations of meeting you, got blocked in 9,999 of them, and still
treats the one remaining timeline as a reason to be optimistic.
The badness is the joke: it fails at flirting by doing statistics.
"""

import os

ENTRY = (
    "I ran 10,000 simulations of our first date. "
    "In 9,999 of them you blocked me, so statistically, this is the one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
