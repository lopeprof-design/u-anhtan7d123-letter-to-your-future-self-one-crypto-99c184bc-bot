#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter (1-500 characters) to /output/entry.txt.
Deterministic: the same letter on every run. Standard library only,
no network, no environment secrets, nothing read from outside the repo.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold everything at 2 a.m. because the chart was red "
    "and your hands were shaking? You lost $340 and slept fine \u2014 the money was gone, "
    "but so was the fear. That was the night you learned the price is not the plan. "
    "Now you check once a week, you write the reason before you buy, and you never "
    "sell while scared.\n"
    "\n"
    "Keep it that way. \u2014 You, December 2026"
)


def validate(text: str) -> None:
    """The sealed gate: /output/entry.txt must be UTF-8 text of 1-500 chars."""
    if not 1 <= len(text) <= 500:
        raise SystemExit(f"letter must be 1-500 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("letter must not be only whitespace")


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    validate(LETTER)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)} chars to {path}")


if __name__ == "__main__":
    main()
