#!/usr/bin/env python3
"""One unsendable line to the boss: the reply-all typo incident.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "Mr. Hart, you reply-all'd 'per my last email' to 214 people at "
    "8:03 a.m. over a typo on slide 9, then asked why nobody speaks "
    "up — we do, in the 213-person chat without you."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
