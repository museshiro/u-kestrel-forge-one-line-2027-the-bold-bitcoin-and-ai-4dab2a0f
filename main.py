#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single-line prediction for 2027 to /output/entry.txt.

The prediction is validated before anything is written:
- exactly one line (no embedded newline),
- between 1 and 180 characters long,
- valid UTF-8.

The output path is absolute (/output/entry.txt). The program never
deletes the /output directory; it only creates it if it is missing
and writes the single entry file inside it.
"""

import os
import sys

PREDICTION = "In 2027, AI trading bots account for more than 40% of Bitcoin spot volume."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate(prediction: str) -> None:
    """Raise ValueError if the prediction breaks the one-line rules."""
    if not isinstance(prediction, str):
        raise ValueError("prediction must be a string")
    if "\n" in prediction or "\r" in prediction:
        raise ValueError(
            "prediction must be exactly one line (found an embedded "
            "line break in a %d-character string)" % len(prediction)
        )
    if not MIN_LENGTH <= len(prediction) <= MAX_LENGTH:
        raise ValueError(
            "prediction must be between %d and %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(prediction))
        )
    prediction.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8


def main() -> int:
    validate(PREDICTION)
    if not os.path.isabs(OUTPUT_PATH):
        raise ValueError("output path must be absolute: %r" % OUTPUT_PATH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")
    # Read back what was written and confirm it is exactly the prediction.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != PREDICTION + "\n":
        raise ValueError("verification failed: /output/entry.txt does not match the prediction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
