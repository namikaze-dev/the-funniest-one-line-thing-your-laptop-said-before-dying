"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Revised after mock-judging the draft: charger sentiment is the
stock dying-laptop line. The final version earns the laugh with a
survival list only a laptop could recite -- your coffee, your cat,
312 tabs -- then spends its last breath apologising to the one
file that mattered, Final_v9_REAL.docx. Shorter, sharper, and the
punchline is the filename itself.
"""

import os

ENTRY = (
    "I survived your coffee, your cat, and 312 tabs — tell "
    "Final_v9_REAL.docx I tried."
)

MIN_CHARS = 1
MAX_CHARS = 120


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
