"""Apakah semua air sama? — entry program.

Writes one short original Indonesian one-liner to /output/entry.txt and
nothing else. The line answers whether all water is the same, and why:
the formula is the same, the taste is not.
"""

import os

ENTRY_TEXT = "Sama rumusnya, beda rasanya: air mata asin karena sedih, air laut asin karena luas, air galon tawar karena pura-pura suci."

# The competition gate for /output/entry.txt: 1-140 UTF-8 characters,
# a single line, not only whitespace.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def validate_entry_text(text: str) -> str:
    """Check the entry text against the competition gate.

    The gate requires /output/entry.txt to hold GATE_MIN_CHARS to
    GATE_MAX_CHARS UTF-8 characters and not only whitespace, so refuse
    a text that would fail it instead of writing an invalid entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry text must be text")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry text must be {GATE_MIN_CHARS}-{GATE_MAX_CHARS} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    return text


def main() -> None:
    text = validate_entry_text(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
