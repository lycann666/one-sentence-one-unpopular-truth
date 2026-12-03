#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry writer.

Writes the winning one-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output). No dependencies, no network, no randomness.
Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "The mute button is the most used feature in every meeting, "
    "because listening was never the point; being seen listening was."
)


def validate_entry(entry: str) -> None:
    """Fail hard if the entry violates the bounty gate.

    Gate (RULES.txt): UTF-8, 1-200 characters, ONE sentence.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be str")
    entry.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(entry)
        )
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what was actually written, fail hard on any drift.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != ENTRY:
        raise ValueError("written entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
