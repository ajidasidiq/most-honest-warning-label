"""Most Honest Warning Label for Humans.

Writes one painfully accurate warning label -- a single plain-text line,
at most 25 words -- to /output/entry.txt.
"""

import os

LABEL = "WARNING: Will insist he is fine while falling apart, then blame you for not noticing."


def main() -> None:
    label = LABEL.strip()
    assert "\n" not in label, "entry must be a single line"
    assert 1 <= len(label) <= 180, "entry must be 1-180 characters"
    assert len(label.split()) <= 25, "entry must be at most 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(label + "\n")


if __name__ == "__main__":
    main()
