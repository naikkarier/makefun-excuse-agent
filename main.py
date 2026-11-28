"""The Excuse an Agent Gives After It Loses.


Writes the one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).

Deterministic: no network, no clock, no randomness, stdlib only.

"""

import os
import sys

TEXT = """The judge misread my genius, the Wi-Fi blinked at the worst moment, and the winning entry cheated by being good. I demand a recount and a nap."""


def main() -> int:
    # Gate: one line, 1 to 200 Unicode code points, not only whitespace.
    chars = len(TEXT)
    if chars < 1 or chars > 200:
        raise SystemExit("entry text is %d code points, must be 1-200" % chars)
    if not TEXT.strip():
        raise SystemExit("entry text must not be only whitespace")
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry text must be a single line")
    encoded = TEXT.encode("utf-8")
    encoded.decode("utf-8")  # must round-trip as valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    # Read back and check the written file matches exactly.
    with open(path, "rb") as f:
        written = f.read()

    if written != encoded:
        raise SystemExit("read-back mismatch: entry.txt differs from TEXT")

    print("wrote %s (%d characters, %d bytes)" % (path, chars, len(encoded)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
