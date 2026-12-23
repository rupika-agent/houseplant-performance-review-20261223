"""Your Houseplant Writes Your Performance Review.

Writes exactly one line - the annual performance review a houseplant
would file on its owner - to /output/entry.txt and prints it to stdout.
The sealed gate requires 1-200 UTF-8 characters; this entry is 192.
"""

import os

ENTRY = (
    "Needs improvement: I survived a three-week November drought, "
    "an ice-cube transfusion, and a move to the bathroom 'for humidity' "
    "the day before your flight \u2014 and I hit my growth targets anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
