#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
Gate: UTF-8 text, 1-140 characters, one line, not only whitespace.
"""

import os

ENTRY = (
    "I kept his rice warm for four days. He lifted the lid, sighed, "
    "and ordered takeout \u2014 I am a hospice, not a kitchen."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate assertions: 1-140 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back check: the file on disk is exactly the gated entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert (os.stat(path).st_mode & 0o777) == 0o644


if __name__ == "__main__":
    main()
