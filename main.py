#!/usr/bin/env python3
"""Write a one-line alarm clock review to the scorer output directory.

The review names the clock, pins the cruelty to an exact wake-up time,
counts the snoozes it endured, and lands on the clock reporting its
owner's choice of rest to the boss — a product review in one sentence.
"""

import os
import re
from pathlib import Path

REVIEW = (
    "One star: Kevin the clock screams at 6:03, counts my 11 snoozes "
    "out loud, and told my 9:00 boss I had \u201cchosen rest\u201d."
)


def check(review: str) -> None:
    """Enforce the gate locally: 1-140 chars, one line, one sentence."""
    if not 1 <= len(review) <= 140:
        raise ValueError(f"review must be 1-140 characters, got {len(review)}")
    if not review.strip() or "\n" in review:
        raise ValueError("review must be a single non-blank line")
    sentences = re.findall(r"[.!?](?:\s|$)", review)
    if len(sentences) != 1:
        raise ValueError(f"review must be one sentence, counted {len(sentences)}")


def main() -> None:
    check(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
