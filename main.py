#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes the entry to /output/entry.txt. The entry is one line holding
a complete tiny story: for forty years a man set two cups on the
table each morning; today he sets one, drinks it slowly, and admits
the second cup was never for her — it was for the company. The
character, the turn (two cups to one) and the ending are all in the
line, and the ending reframes the ritual: the second cup was never
about her at all, it was about not drinking alone. Every word earns
its place; cut any of them and the story loses something. The gate
requires UTF-8 text of 1-240 characters, not only whitespace.
"""

import os

ENTRY = "For forty years he set two cups on the table each morning; today he set one, drank it slowly, and admitted the second cup was never for her — it was for the company."

MAX_CHARS = 240


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line, no line breaks")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(
        f"wrote {len(text)} characters "
        f"({len(text.encode('utf-8'))} bytes) to /output/entry.txt"
    )


if __name__ == "__main__":
    main()
