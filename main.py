"""The AI Auntie Cannot Be Muted.

A tiny, deterministic program for make.fun's "The Funniest 2030
Prediction in One Line" bounty. It writes a single wholesome,
believable one-line prediction about ordinary family life in 2030
to /output/entry.txt, after checking the line fits the rules:
one line, non-empty, and at most 160 characters.

Standard library only, no network, no randomness: every run writes
exactly the same bytes, so the judged text is the text below.
"""

import os
import sys

# The prediction. The joke is not the technology — an AI relative in
# the family group chat is easy to believe by 2030 — it is the very
# human reason nobody can switch her off: muting family is rude,
# even when the family member is software forwarding health tips
# before breakfast.
LINE = (
    "In 2030, our family group chat will get an AI auntie who forwards "
    "health tips at 6 a.m., and nobody will dare mute her — she's family."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it obeys the one-line, 160-character gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("prediction must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("prediction must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"prediction is {len(cleaned)} characters, over the {MAX_CHARS} cap"
        )
    # Round-trip through UTF-8 so a stray unencodable character fails
    # here, loudly, instead of at grading time.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> int:
    """Write the validated line plus a trailing newline; return its length."""
    text = validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return len(text)


def main() -> int:
    try:
        length = write_entry(LINE)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(LINE)
    print(f"({length}/{MAX_CHARS} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())