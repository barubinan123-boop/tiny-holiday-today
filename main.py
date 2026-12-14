"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (name plus a one-line way to celebrate it,
at most 140 characters) to /output/entry.txt. Pure Python 3.13 standard
library, deterministic, no network.
"""

import os

ENTRY = (
    "Fridgegallery Opening: tape your wobbliest doodle to the fridge, "
    "applaud it for 17 seconds, toast it with tap water like gallery wine."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
