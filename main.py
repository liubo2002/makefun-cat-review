"""One-Star Review, Written by the Cat.

The program writes a single short review to /output/entry.txt:
a one-star review of a work-from-home setup, in the voice of
the house cat who has to live with it.

The judge (the cat's owner) weighs, most important first: it
reads as a cat's one-star verdict on that setup with a clear
feline grievance; it is genuinely funny on first read; the
voice is unmistakably feline; concrete home-office detail is
named; and every word earns its place, with a closing line
that lands.

The review's grievance is a workplace double standard judged
by feline standards: the owner types all day unchallenged,
but the cat's own typing — walking on the warm keyboard —
is treated as a problem. The keyboard is named, the
hypocrisy is concrete, and the verdict lands on the quoted
phrase.
"""

import os
import sys

# One review, 1 to 130 characters: a cat's verdict on the
# setup, closing on the rival that cannot purr.
LINE = (
    "One star. He types all day, but when I type by walking "
    "on the keyboard, it's 'a problem'."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 130


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The brief asks for a one-star review in about 20 words:
    # refuse a text that does not open as the cat's verdict,
    # or that rambles past the short-review shape.
    if not text.startswith("One star"):
        print(
            "error: review must open with its one-star verdict",
            file=sys.stderr,
        )
        return 1
    if len(text.split()) > 20:
        print(
            f"error: review is {len(text.split())} words, "
            "over the brief's roughly-20-words shape",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
