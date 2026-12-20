"""Toddler's One-Line Negotiation entry.

Writes a single toddler negotiation line to /output/entry.txt.
The joke: a bedtime ultimatum powered by tiny-tree broccoli blackmail.
Picked over four alternates for its specific scene (Teddy, broccoli),
one clear twist (the toddler holds leverage), deadpan toddler logic,
and a punchline that lands on first read without padding.
"""

import os

LINE = (
    "One more story, or I tell Teddy you said broccoli was tiny trees "
    "and he believed you."
)

assert 1 <= len(LINE) <= 120, "line must fit the 120-character gate"
assert "\n" not in LINE, "entry must stay truly one line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
