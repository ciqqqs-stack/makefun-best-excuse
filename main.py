#!/usr/bin/env python3
"""Write the Best Excuse Wins entry line to /output/entry.txt."""

import os

ENTRY = (
    "The deadline was in my calendar, my calendar was in the cloud, "
    "and the cloud spent the morning pretending it had never met "
    "either of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "entry.txt is not byte-identical to ENTRY"
    char_count = len(ENTRY)
    sentence_count = ENTRY.count(".")
    print(f"Wrote {char_count} characters to /output/entry.txt")
    print(f"Character count: {char_count} (gate: 1-140)")
    print(f"Sentence count: {sentence_count} (gate: single sentence)")


if __name__ == "__main__":
    main()
