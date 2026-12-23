"""What your empty mug texts you at 3 PM: one line, 160 characters.

Writes a single text message from an empty desk mug begging its
drinker for an afternoon refill. Deterministic, stdlib only.
"""

import os

# Lowercase texting voice; the kettle threat lands last.
TEXT = (
    "hey, it's your mug. empty since the 10 a.m. standup, i'm down to "
    "a brown ring and broken promises — refill me before i start "
    "texting the kettle"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
