#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown.

Writes a single weird job title to /output/entry.txt with no trailing
newline. The title is a real-sounding job with one hilariously specific
twist: a ghostwriter — someone paid to write in another person's voice —
whose entire job is writing apologies for billionaires, the people rich
enough to outsource saying sorry.
"""

import os

ENTRY = "Apology Ghostwriter for Billionaires"
MAX_CHARS = 60


def main():
    # Gate assertions, matching the kit's sealed scorer exactly:
    # 1-60 UTF-8 characters, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")  # must be valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
