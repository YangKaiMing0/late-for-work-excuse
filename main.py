"""One Line Only: The Late-for-Work Excuse.

Writes a single funny excuse for being late to work to /output/entry.txt.
Standard library only; the output is deterministic.
"""

import os

# The gate allows 1 to 120 characters, so the line is kept short on purpose
# and written with no trailing newline: every character counts.
EXCUSE = (
    "Sorry I'm late \u2014 my fridge locked me out until I accepted "
    "its new terms and conditions, and I actually read them."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
