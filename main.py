#!/usr/bin/env python3
"""Rice Cooker Says entry.

Writes one line, spoken by a rice cooker that has watched its person
from the counter for years, to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "My warm light outlasted three girlfriends and 214 unrinsed pots. "
    "Only the second rinsed the rice twice. You kept the wrong one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
