#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, falsifiable prediction about Bitcoin and AI in
2027 to /output/entry.txt (UTF-8, one line, 1-180 characters).

Deterministic: no input, no network, no randomness, no dependencies
beyond the Python 3 standard library. The prediction is a fixed
string chosen at build time; running this program always produces
the exact same file.
"""

import os
import sys

# The prediction: one declarative sentence, one coherent causal chain.
# - names Bitcoin, AI, and 2027 explicitly
# - one bold threshold ($500,000) plus one concrete trigger ($10B of buys)
# - no hedge words, no conditional ("when"/"if"/"after"), no second claim
PREDICTION = "In 2027, AI agents buy $10 billion of Bitcoin and push BTC past $500,000."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> int:
    line = PREDICTION.strip()
    if not (1 <= len(line) <= MAX_CHARS):
        print(
            f"error: prediction is {len(line)} characters, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
