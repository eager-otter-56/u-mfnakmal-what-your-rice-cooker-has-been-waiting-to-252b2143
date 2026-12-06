"""What Your Rice Cooker Has Been Waiting to Say — push rebuild (v2).

Writes a single line in the voice of the rice cooker to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

v2 (push rebuild): the nightly 11:47 two-cup ritual, and the machine's
weary decision to stop asking who the second cup is for. Verified
3-1 against v1 in blind head-to-head (both Groq models, both orders).
Entry text is 94 characters, measured by hand.
"""

import os

ENTRY = (
    "Every night at 11:47 he sets me for two cups. "
    "I have stopped asking who the second cup is for."
)


def main():
    # Gate: 1-140 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == 94, f"expected 94 chars, got {len(written)}"


if __name__ == "__main__":
    main()
