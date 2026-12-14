"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (name plus a one-line way to celebrate it,
at most 140 characters) to /output/entry.txt. Pure Python 3.13 standard
library, deterministic, no network.
"""

import os

# Hook structure: the invented compound name ("Fridgegallery") promises a
# formal art opening, then three doable beats cash that promise in at home --
# tape the doodle up, applaud it, toast it. The 17 seconds is deliberately
# odd and precise: long enough to feel ceremonial, short enough that anyone
# will actually stand there clapping, and specific enough to be funny where
# a round "a minute" would read as filler. It ends on the tap-water-as-
# gallery-wine twist with no moral or explanation after the punchline.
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
