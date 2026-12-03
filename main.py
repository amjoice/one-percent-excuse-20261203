"""The One Percent Excuse — tab-closing revenge edition.

A laptop dying at one percent battery spends its last charge on the one
act its user never managed: closing the 47 open tabs. This program writes
that single line to /output/entry.txt. Plain text, one line, stdlib only.
"""

import os

ENTRY = "One percent left — just enough to finally close your 47 tabs the way you never could."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
