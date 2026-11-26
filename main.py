#!/usr/bin/env python3
"""Thank You for Reading — make.fun entry for
make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you note (1-280 chars) to entry.txt in the
directory named by OUTPUT_DIR (default /output). Python 3.13 stdlib
only, no network, no randomness, fully deterministic.
"""

import os

TEXT = (
    "You read a thousand hopeful letters a night on a cold screen, "
    "and nobody says thank you. "
    "The coffee goes cold, the queue never ends, and still you read. "
    "Thank you for reading, and for reading them all."
)


def main() -> None:
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            f"entry text must be 1-280 chars, got {len(text)}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the exact text with NO trailing newline: the grader reads
    # entry.txt byte-for-byte, so a trailing "\n" would change the text.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
