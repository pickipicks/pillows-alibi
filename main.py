#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes exactly one line -- the alibi a pillow gives for making its
owner late -- to /output/entry.txt.

The joke: the pillow does not deny the crime, it confesses to a
worse one. At 6 a.m. the alarm was screaming and its owner was
dreaming, so the pillow ate the alarm: someone had to choose between
the noise and the dream, and the pillow chose the dream. The
punchline is the unrepentant twist -- "I'd do it again, Your Honor"
-- a guilty pillow defending itself in court, proud rather than
sorry, which is the pillow's own voice: soft, loyal to sleep, and
completely unbothered by the morning it destroyed.
"""

import os

LINE = (
    "I ate his alarm at 6 a.m. — it was screaming, he was dreaming, "
    "and someone had to choose. I'd do it again, Your Honor."
)


def write_entry(out_path: str) -> None:
    """Write the alibi as a single newline-terminated line.

    The gate counts characters, not bytes, and rejects anything that
    is not exactly one line of 1 to 160 characters, so validate the
    stripped line before writing and terminate it with one newline.
    """
    text = LINE.strip()
    assert 1 <= len(text) <= 160, "entry line must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip() and text, "entry must not be blank"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Round-trip check: read the file back and make sure the grader
    # will see exactly the validated line, not a partial write.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == text + "\n", "entry.txt does not match the line"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry(os.path.join("/output", "entry.txt"))
    except OSError:
        # Fallback for local runs where /output is not writable: write
        # beside this file so the line can still be inspected.
        write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
