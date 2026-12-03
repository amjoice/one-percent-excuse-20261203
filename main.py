"""The One Percent Excuse — last-charge tab purge.

At one percent battery, the laptop finally does what its owner kept
postponing: it closes the 47 tabs. The excuse is written as a single
plain-text line to /output/entry.txt using only the standard library.
"""

import os

OPENING = "One percent left — just enough to finally close your 47 tabs"
CLOSING = " the way you never could."
ENTRY = OPENING + CLOSING


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
