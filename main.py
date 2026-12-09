#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt (override with MAKEFUN_OUTPUT_DIR).
"""

import os

ENTRY = "Promoted twice, divorced once, still eats standing over the sink at midnight: I have watched every choice, and I would not renew his contract."
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
