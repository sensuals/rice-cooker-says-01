#!/usr/bin/env python3
"""Rice Cooker Says entry.

Writes one line, spoken by a rice cooker that has watched its person
from the counter for years, to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "Ten years I've watched you skip dinner for deadlines, so tonight "
    "I kept the rice warm and judged you in silence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
