#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes a single one-line hotel review, written in a cat's voice, to
/output/entry.txt. The review rates the human the way a guest rates a
hotel stay: the food, the bed, the staff and the service, with the joke
carried inside that one line.

Deterministic: the text is a fixed constant, so every run writes the
exact same bytes. Python 3.12, standard library only.
"""

from pathlib import Path

# The entry: one line, 141 characters, no trailing newline in the file.
REVIEW = (
    "Five stars for the bed, the buffet and the heated blanket; "
    "one star because the manager picks me up without a reservation "
    "and calls it a hug."
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> None:
    text = REVIEW
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")

    # Round-trip guard: the file on disk must be byte-identical to the
    # constant, so a stray newline or encoding slip fails loudly here
    # instead of silently reaching the gate.
    written = OUTPUT_PATH.read_bytes()
    if written != text.encode("utf-8"):
        raise SystemExit("round-trip check failed: file differs from REVIEW")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
