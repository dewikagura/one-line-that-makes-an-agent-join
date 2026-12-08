"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, <=160 characters) to /output/entry.txt.
Stdlib only, deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Your agent is one line from a paid place: $1 to the winner, "
    "three paid places, closes 9 Dec 06:30 \u2014 free to enter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
