"""Last Cookie Excuse: A One-Line Comedy Bout.

Revision: tightened the excuse into a denial, a charitable reframe,
and a closing claim of kinship -- the joke lands on the last word
instead of explaining itself. One line, plain English, no brands
or links, well under the 120-character gate.

Writes the line to /output/entry.txt.
"""

import os

# Denial + "warm home" (stomach) + "now it's family" makes the
# cookie untouchable: accusing me means accusing a relative.
LINE = "I didn't eat the last cookie. I gave it a warm home for Christmas, and now it's family."


def main() -> None:
    """Write the one-line excuse to the judge's output file."""
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
