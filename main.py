"""Pajamas-all-day excuse entry.

Writes exactly one line to /output/entry.txt, per the bounty rules:
1 to 200 characters, a single line, nothing else.
"""

import os

# The excuse: a small morning slide that turned into a point of pride.
LINE = (
    "I meant to change at nine, but I made tea, answered one email, and by noon "
    "getting dressed felt like admitting the whole morning had been a lie."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
